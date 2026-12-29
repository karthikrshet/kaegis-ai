"""The gateway. It speaks the chat completions format, so an app only changes its base URL."""

from __future__ import annotations

import copy
import json
from collections.abc import Callable
from typing import Any

import httpx
from fastapi import FastAPI, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse

from kaegis.config import Config, Target
from kaegis.privacy import Mask, secrets_in
from kaegis.store import Key, OverBudget, Store

MAX_BODY = 1_000_000
#: Another provider may do better with these. A 400 would fail there too.
TRY_NEXT = {401, 403, 404, 408, 409, 425, 429}
#: After these, the request may have arrived, and the provider may have charged for it.
MAYBE_CHARGED = (httpx.ReadTimeout, httpx.WriteTimeout, httpx.ReadError, httpx.WriteError, httpx.RemoteProtocolError)
#: A field that is not here could carry personal data past the check. `user` is often an email address.
FIELDS = {
    "model", "messages", "stream", "n", "max_tokens", "max_completion_tokens", "temperature", "top_p", "stop", "seed",
    "frequency_penalty", "presence_penalty", "tools", "tool_choice", "parallel_tool_calls", "response_format",
    "reasoning_effort",
}  # fmt: skip
MESSAGE_FIELDS = {"role", "content", "name", "tool_calls", "tool_call_id"}


class Refused(Exception):
    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(message)
        self.status, self.code, self.message = status, code, message


def check_fields(value: Any, known: set[str], where: str) -> None:
    if not isinstance(value, dict):
        raise Refused(400, "invalid_request", f"{where} must be an object")
    if unknown := sorted(set(value) - known):
        raise Refused(400, "unknown_field", f"{where} has a field that Kaegis does not know: {unknown[0]}")


def each_text(messages: Any, change: Callable[[str], str]) -> None:
    """Calls `change` for every text in the messages. What cannot be read cannot be checked, so it is refused."""
    if not isinstance(messages, list) or not messages:
        raise Refused(400, "invalid_request", "`messages` must be a list with at least one message")
    for message in messages:
        if not isinstance(message, dict):
            raise Refused(400, "invalid_request", "Every message must be an object")
        content = message.get("content")
        if isinstance(content, str):
            message["content"] = change(content)
        elif isinstance(content, list):
            for part in content:
                if not isinstance(part, dict) or part.get("type") != "text" or not isinstance(part.get("text"), str):
                    raise Refused(400, "unsupported_content", "Only text can be checked for personal data")
                part["text"] = change(part["text"])
        elif content is not None:
            raise Refused(400, "invalid_request", "`content` must be text")
        for call in message.get("tool_calls") or []:
            function = call.get("function") if isinstance(call, dict) else None
            if not isinstance(function, dict) or not isinstance(function.get("arguments"), str):
                raise Refused(400, "invalid_request", "`tool_calls` are not in the expected format")
            function["arguments"] = change(function["arguments"])


class Gateway:
    def __init__(self, config: Config, store: Store, client: httpx.Client | None = None) -> None:
        self.config, self.store = config, store
        self.client = client or httpx.Client(timeout=config.timeout)

    def login(self, header: str | None) -> Key:
        scheme, _, token = (header or "").partition(" ")
        key = self.store.find_key(token) if scheme.lower() == "bearer" and token else None
        if key is None:
            raise Refused(401, "invalid_api_key", "This key is not known")
        return key

    def complete(self, key: Key, body: Any) -> dict[str, Any]:
        check_fields(body, FIELDS, "The request")
        name = body.get("model")
        targets = self.config.models.get(name) if isinstance(name, str) else None
        if targets is None:
            raise Refused(404, "model_not_found", f"Known models: {', '.join(sorted(self.config.models))}")
        if body.get("stream"):
            raise Refused(400, "unsupported", "Streaming is not supported yet")
        if body.get("n", 1) != 1:
            raise Refused(400, "unsupported", "`n` must be 1")

        request, mask = self._clean(key, name, copy.deepcopy(body))
        limit = (
            request.pop("max_completion_tokens", None)
            or request.pop("max_tokens", None)
            or self.config.max_output_tokens
        )
        request.pop("max_tokens", None)
        if not isinstance(limit, int) or not 0 < limit <= self.config.max_output_tokens:
            raise Refused(400, "invalid_request", f"At most {self.config.max_output_tokens} output tokens are allowed")

        # One token is at least one byte of text. This is too much on purpose, and is corrected afterwards.
        most_input = len(repr(request).encode())
        try:
            call = self.store.reserve(key, max(target.cost(most_input, limit) for target in targets))
        except OverBudget:
            self.store.log(key=key.name, model=name, outcome="over budget")
            raise Refused(402, "over_budget", "The monthly budget of this key does not cover this request") from None

        target, answer, lost = self._ask(targets, request, limit, most_input, call, key, name)
        usage = answer.get("usage") or {}
        used = usage.get("prompt_tokens"), usage.get("completion_tokens")
        known = all(isinstance(value, int) and value >= 0 for value in used)
        cost = lost + (target.cost(*used) if known else target.cost(most_input, limit))  # type: ignore[arg-type]
        self.store.settle(call, cost)
        self.store.log(
            key=key.name, model=name, outcome="answered", provider=target.provider, hidden=mask.found,
            input_tokens=used[0], output_tokens=used[1], cost=cost,
        )  # fmt: skip
        try:
            each_text([choice["message"] for choice in answer["choices"]], mask.restore)
        except (KeyError, TypeError, Refused):
            raise Refused(502, "bad_answer", "The provider sent an answer that cannot be read") from None
        return {**answer, "model": name}

    def _clean(self, key: Key, name: Any, request: dict[str, Any]) -> tuple[dict[str, Any], Mask]:
        mask = Mask()

        def look(text: str) -> str:
            mask.reserve(text)
            return text

        each_text(request.get("messages"), look)
        for message in request["messages"]:
            check_fields(message, MESSAGE_FIELDS, "A message")
        if found := secrets_in(json.dumps(request, ensure_ascii=False)):
            self.store.log(key=key.name, model=name, outcome="secret stopped", kinds=found)
            raise Refused(400, "secret_found", f"The request contains a secret ({', '.join(found)}). Replace that key")
        each_text(request["messages"], mask.hide)
        return request, mask

    def _ask(
        self,
        targets: tuple[Target, ...],
        request: dict[str, Any],
        limit: int,
        most_input: int,
        call: int,
        key: Key,
        name: Any,
    ) -> tuple[Target, dict[str, Any], int]:
        """
        Asks one provider after the other. A failure is reported as one, never as an answer.
        Returns who answered, the answer, and what the calls before it may have cost.
        """
        tried: list[str] = []
        lost = 0
        refusal = Refused(502, "no_provider", "No provider could answer")
        for target in targets:
            headers = {"Authorization": f"Bearer {target.key}"} if target.key else {}
            payload = {**request, "model": target.model, "max_tokens": limit}
            try:
                response = self.client.post(f"{target.url}/chat/completions", json=payload, headers=headers)
                answer = response.json() if response.is_success else None
            except (httpx.HTTPError, ValueError) as error:
                tried.append(f"{target.provider}: {type(error).__name__}")
                if isinstance(error, (*MAYBE_CHARGED, ValueError)):
                    lost += target.cost(most_input, limit)
                continue
            if isinstance(answer, dict):
                return target, answer, lost
            tried.append(f"{target.provider}: {response.status_code}")
            if 400 <= response.status_code < 500 and response.status_code not in TRY_NEXT:
                refusal = Refused(400, "provider_refused", f"The provider refused the request ({response.status_code})")
                break
        self.store.settle(call, lost)
        self.store.log(key=key.name, model=name, outcome="failed", tried=tried, cost=lost)
        raise refusal


def create_app(config: Config, store: Store, client: httpx.Client | None = None) -> FastAPI:
    app = FastAPI(title="Kaegis", docs_url=None, redoc_url=None, openapi_url=None)
    gateway = Gateway(config, store, client)

    @app.exception_handler(Refused)
    async def refused(_: Request, error: Refused) -> JSONResponse:
        return JSONResponse({"error": {"code": error.code, "message": error.message}}, error.status)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/v1/models")
    def models(request: Request) -> dict[str, Any]:
        gateway.login(request.headers.get("authorization"))
        return {"object": "list", "data": [{"id": name, "object": "model"} for name in sorted(config.models)]}

    @app.get("/v1/budget")
    def budget(request: Request) -> dict[str, float]:
        key = gateway.login(request.headers.get("authorization"))
        spent = store.spent(key.name)
        return {"budget_usd": key.monthly_budget / 1e6, "spent_usd": spent / 1e6}

    @app.post("/v1/chat/completions")
    async def complete(request: Request) -> dict[str, Any]:
        key = await run_in_threadpool(gateway.login, request.headers.get("authorization"))
        raw = bytearray()
        async for chunk in request.stream():
            raw += chunk
            if len(raw) > MAX_BODY:
                raise Refused(413, "too_large", "The request is too large")
        try:
            body = json.loads(raw)
        except (ValueError, RecursionError):
            raise Refused(400, "invalid_request", "The body is not JSON") from None
        return await run_in_threadpool(gateway.complete, key, body)

    return app
