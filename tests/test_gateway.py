from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import httpx
import pytest
from conftest import World, say


def fail(error: type[httpx.RequestError]) -> httpx.Response:
    raise error("test")


def test_the_provider_never_sees_personal_data_and_the_user_gets_it_back(world: World) -> None:
    world.answer = lambda host, body: say("I will write to [EMAIL_1]")
    answer = world.ask("Tell asha@mail.example about it")
    assert world.sent[0][1]["messages"][0]["content"] == "Tell [EMAIL_1] about it"
    assert answer.json()["choices"][0]["message"]["content"] == "I will write to asha@mail.example"
    assert "asha" not in str(world.store.entries())


def test_text_parts_and_tool_calls_are_checked_too(world: World) -> None:
    def call(to: str) -> dict[str, Any]:
        return {"id": "1", "type": "function", "function": {"name": "mail", "arguments": f'{{"to": "{to}"}}'}}

    message = {"role": "assistant", "content": None, "tool_calls": [call("[EMAIL_1]")]}
    world.answer = lambda host, body: httpx.Response(200, json={"choices": [{"message": message}]})
    messages: list[dict[str, Any]] = [
        {"role": "user", "content": [{"type": "text", "text": "Write to asha@mail.example"}]},
        {"role": "assistant", "content": None, "tool_calls": [call("asha@mail.example")]},
        {"role": "tool", "tool_call_id": "1", "content": "Sent to asha@mail.example"},
    ]
    answer = world.http.post(
        "/v1/chat/completions",
        json={"model": "chat", "messages": messages},
        headers={"Authorization": f"Bearer {world.key}"},
    )
    assert "asha" not in str(world.sent)
    assert (
        answer.json()["choices"][0]["message"]["tool_calls"][0]["function"]["arguments"]
        == '{"to": "asha@mail.example"}'
    )


def test_a_secret_stops_the_request(world: World) -> None:
    secret = "ghp_" + "a1" * 18
    answer = world.ask(f"Why does {secret} not work?")
    assert (answer.status_code, answer.json()["error"]["code"]) == (400, "secret_found")
    assert world.sent == []
    assert secret not in answer.text + str(world.store.entries())


def test_a_secret_in_a_tool_description_stops_it_too(world: World) -> None:
    tools = [{"type": "function", "function": {"name": "x", "description": "AKIA" + "ABCDEFGHIJKLMNOP"}}]
    assert world.ask(tools=tools).json()["error"]["code"] == "secret_found"


@pytest.mark.parametrize(
    "more",
    [
        {"user": "asha@mail.example"},
        {"metadata": {}},
        {"stream": True},
        {"n": 2},
        {"max_tokens": 5000},
        {"max_tokens": -1},
    ],
)
def test_what_cannot_be_checked_is_refused(world: World, more: dict[str, Any]) -> None:
    assert world.ask(**more).status_code == 400
    assert world.sent == []


@pytest.mark.parametrize("content", [[{"type": "image_url", "image_url": {"url": "x"}}], 5, {"a": 1}])
def test_content_that_is_not_text_is_refused(world: World, content: Any) -> None:
    assert world.ask(content).status_code == 400
    assert world.sent == []


@pytest.mark.parametrize(
    "body",
    [
        b"",
        b"[]",
        b"{",
        b"null",
        b'{"model": "chat"}',
        b'{"model": "chat", "messages": []}',
        b'{"model": ["chat"]}',
        b"[" * 100_000,
    ],
)
def test_broken_requests_are_the_callers_mistake(world: World, body: bytes) -> None:
    answer = world.http.post("/v1/chat/completions", content=body, headers={"Authorization": f"Bearer {world.key}"})
    assert answer.status_code in (400, 404)


def test_a_large_request_is_refused(world: World) -> None:
    assert world.ask("a" * 1_100_000).status_code == 413


@pytest.mark.parametrize("header", [None, "Bearer", "Bearer wrong", "Basic abc"])
def test_nobody_gets_in_without_a_key(world: World, header: str | None) -> None:
    headers = {"Authorization": header} if header else {}
    for method, path in [("POST", "/v1/chat/completions"), ("GET", "/v1/models"), ("GET", "/v1/budget")]:
        assert world.http.request(method, path, headers=headers).status_code == 401
    assert world.sent == []


def test_a_revoked_key_stops_working(world: World) -> None:
    assert world.store.revoke_key("app")
    assert world.ask().status_code == 401


def test_the_next_provider_answers_when_the_first_cannot(world: World) -> None:
    for problem in (lambda: httpx.Response(500), lambda: httpx.Response(429), lambda: fail(httpx.ConnectError)):
        world.sent.clear()
        world.answer = lambda host, body, problem=problem: problem() if host == "first.test" else say("From the second")  # type: ignore[misc]
        assert world.ask().json()["choices"][0]["message"]["content"] == "From the second"
        assert [(host, body["model"]) for host, body, _ in world.sent] == [
            ("first.test", "big"),
            ("second.test", "small"),
        ]
        assert world.sent[1][2] is None, "the key of the first provider must not reach the second"


def test_when_nobody_can_answer_there_is_no_answer(world: World) -> None:
    world.answer = lambda host, body: httpx.Response(503)
    answer = world.ask()
    assert (answer.status_code, answer.json()["error"]["code"]) == (502, "no_provider")
    assert world.store.spent("app") == 0
    assert world.store.entries()[-1]["tried"] == ["first: 503", "second: 503"]


def test_a_request_that_is_wrong_is_not_sent_to_everybody(world: World) -> None:
    world.answer = lambda host, body: httpx.Response(400, json={"error": "too long"})
    assert world.ask().json()["error"]["code"] == "provider_refused"
    assert len(world.sent) == 1


def test_an_answer_that_cannot_be_read_is_an_error(world: World) -> None:
    for body in ({}, {"choices": [{}]}, {"choices": "x"}, {"choices": [{"message": {"content": 5}}]}):
        world.answer = lambda host, sent, body=body: httpx.Response(200, json=body)  # type: ignore[misc]
        assert world.ask().status_code == 502


def test_the_real_use_is_charged(world: World) -> None:
    world.answer = lambda host, body: say("Hello", (100, 20))
    world.ask()
    assert world.store.spent("app") == 100 * 2 + 20 * 10
    budget = world.http.get("/v1/budget", headers={"Authorization": f"Bearer {world.key}"}).json()
    assert budget == {"budget_usd": 1.0, "spent_usd": 0.0004}


def test_without_a_count_the_most_possible_is_charged(world: World) -> None:
    world.answer = lambda host, body: say("Hello", None)
    world.ask(max_tokens=100)
    assert world.store.spent("app") > 100 * 10


def test_a_lost_answer_may_have_cost_money(world: World) -> None:
    world.answer = lambda host, body: fail(httpx.ReadTimeout) if host == "first.test" else say("Late", (10, 10))
    world.ask(max_tokens=100)
    assert world.store.spent("app") > 100 * 10 + 20


def test_requests_at_the_same_moment_cannot_spend_more_than_the_budget(tmp_path: Path) -> None:
    world = World(tmp_path, budget=30_000)
    world.answer = lambda host, body: say("Hello", None)
    with ThreadPoolExecutor(12) as pool:
        codes = list(pool.map(lambda _: world.ask(max_tokens=1000).status_code, range(24)))
    assert set(codes) == {200, 402}
    assert 0 < world.store.spent("app") <= 30_000
    assert len(world.sent) == codes.count(200)


def test_a_changed_log_is_noticed(world: World) -> None:
    for _ in range(4):
        world.ask()
    assert world.store.verify()[:2] == (4, None)
    with world.store._connect() as db:
        db.execute("UPDATE audit SET entry = replace(entry, '\"cost\": ', '\"cost\": 1') WHERE id = 3")
    assert world.store.verify()[:2] == (2, 3)
    with world.store._connect() as db:
        db.execute("DELETE FROM audit WHERE id <= 3")
    assert world.store.verify()[:2] == (0, 1)
