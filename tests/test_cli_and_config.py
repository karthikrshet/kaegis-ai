from __future__ import annotations

from pathlib import Path

import pytest

from kaegis.cli import main
from kaegis.config import ConfigError, load, parse


def test_a_key_is_made_once_and_revoked(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    db = ["--db", str(tmp_path / "k.db")]
    assert main([*db, "key", "shop", "--budget", "2.50"]) == 0
    key = capsys.readouterr().out.strip()
    assert key.startswith("kg_")
    assert key.encode() not in (tmp_path / "k.db").read_bytes()
    assert main([*db, "key", "shop", "--budget", "1"]) == 1
    assert main([*db, "key", "shop", "--revoke"]) == 0
    assert main([*db, "key", "shop", "--revoke"]) == 1
    assert main([*db, "audit", "--verify"]) == 0


@pytest.mark.parametrize("budget", ["-1", "abc", "nan", "inf"])
def test_a_budget_is_an_amount(tmp_path: Path, budget: str) -> None:
    with pytest.raises(SystemExit):
        main(["--db", str(tmp_path / "k.db"), "key", "shop", f"--budget={budget}"])


def test_the_example_works(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "x")
    config = load(Path(__file__).parent.parent / "kaegis.example.toml")
    assert [target.provider for target in config.models["chat"]] == ["cloud", "local"]
    assert config.models["chat"][0].cost(1_000_000, 0) == 1_000_000


def test_mistakes_are_named(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.delenv("NOT_SET", raising=False)
    target = {"provider": "a", "model": "m", "input_price": 1, "output_price": 1}
    for data, message in [
        ({}, "no .models."),
        ({"models": {"x": {}}}, "no targets"),
        ({"models": {"x": {"targets": [target]}}}, "no .providers.a."),
        (
            {"providers": {"a": {"url": "u", "key_env": "NOT_SET"}}, "models": {"x": {"targets": [target]}}},
            "NOT_SET is empty",
        ),
        ({"providers": {"a": {"url": "u"}}, "models": {"x": {"targets": [{**target, "input_price": -1}]}}}, "negative"),
        ({"providers": {"a": {"url": "u"}}, "models": {"x": {"targets": [{"provider": "a"}]}}}, "missing"),
    ]:
        with pytest.raises(ConfigError, match=message):
            parse(data)
    with pytest.raises(ConfigError, match="Copy kaegis.example.toml"):
        load(tmp_path / "none.toml")
