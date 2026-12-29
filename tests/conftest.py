from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx
import pytest
from fastapi.testclient import TestClient

from kaegis.app import create_app
from kaegis.config import Config, Target
from kaegis.store import Store


def say(text: str, used: tuple[int, int] | None = (10, 5)) -> httpx.Response:
    usage = {"usage": {"prompt_tokens": used[0], "completion_tokens": used[1]}} if used else {}
    return httpx.Response(
        200,
        json={
            "id": "x",
            "model": "real",
            "choices": [{"index": 0, "message": {"role": "assistant", "content": text}}],
            **usage,
        },
    )


class World:
    """The gateway, with providers that the test plays itself."""

    def __init__(self, path: Path, budget: int = 1_000_000) -> None:
        self.sent: list[tuple[str, dict[str, Any], str | None]] = []
        self.answer: Callable[[str, dict[str, Any]], httpx.Response] = lambda host, body: say("Hello")
        self.store = Store(path / "kaegis.db")
        self.key = self.store.add_key("app", budget)
        targets = (
            Target("first", "https://first.test/v1", "first-key", "big", 2, 10),
            Target("second", "https://second.test/v1", None, "small", 1, 1),
        )
        client = httpx.Client(transport=httpx.MockTransport(self._provider))
        self.http = TestClient(create_app(Config({"chat": targets}, max_output_tokens=1000), self.store, client))

    def _provider(self, request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        self.sent.append((request.url.host, body, request.headers.get("authorization")))
        return self.answer(request.url.host, body)

    def ask(self, text: Any = "Hi", key: str | None = None, **more: Any) -> httpx.Response:
        body = {"model": "chat", "messages": [{"role": "user", "content": text}], **more}
        return self.http.post("/v1/chat/completions", json=body, headers={"Authorization": f"Bearer {key or self.key}"})


@pytest.fixture
def world(tmp_path: Path) -> World:
    return World(tmp_path)
