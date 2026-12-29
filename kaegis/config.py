"""Reads kaegis.toml: which providers exist, and which model a name stands for."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Target:
    """One model at one provider. Prices are dollars per million tokens."""

    provider: str
    url: str
    key: str | None
    model: str
    input_price: float
    output_price: float

    def cost(self, input_tokens: int, output_tokens: int) -> int:
        """In millionths of a dollar, which makes the price per million tokens the price per token."""
        exact = input_tokens * self.input_price + output_tokens * self.output_price
        return int(-(-exact // 1))  # rounded up


@dataclass(frozen=True)
class Config:
    models: dict[str, tuple[Target, ...]]
    timeout: float = 60
    max_output_tokens: int = 4096


def _take(table: dict[str, Any], name: str, kinds: type | tuple[type, ...], where: str) -> Any:
    if name not in table:
        raise ConfigError(f"{where}: `{name}` is missing")
    if not isinstance(table[name], kinds) or isinstance(table[name], bool):
        raise ConfigError(f"{where}: `{name}` has the wrong type")
    return table[name]


def _target(row: dict[str, Any], providers: dict[str, Any], where: str) -> Target:
    provider = _take(row, "provider", str, where)
    if provider not in providers:
        raise ConfigError(f"{where}: there is no [providers.{provider}]")
    settings = providers[provider]
    key = None
    if variable := settings.get("key_env"):
        key = os.environ.get(variable)
        if not key:
            raise ConfigError(f"[providers.{provider}]: the environment variable {variable} is empty")
    prices = [float(_take(row, name, (int, float), where)) for name in ("input_price", "output_price")]
    if min(prices) < 0:
        raise ConfigError(f"{where}: a price cannot be negative")
    url = str(_take(settings, "url", str, f"[providers.{provider}]")).rstrip("/")
    return Target(provider, url, key, _take(row, "model", str, where), *prices)


def parse(data: dict[str, Any]) -> Config:
    models = {}
    for name, model in data.get("models", {}).items():
        rows = model.get("targets", [])
        if not rows:
            raise ConfigError(f"[models.{name}] has no targets")
        models[name] = tuple(_target(row, data.get("providers", {}), f"[models.{name}]") for row in rows)
    if not models:
        raise ConfigError("There are no [models]")
    return Config(models, float(data.get("timeout", 60)), int(data.get("max_output_tokens", 4096)))


def load(path: str | Path) -> Config:
    try:
        return parse(tomllib.loads(Path(path).read_text()))
    except FileNotFoundError:
        raise ConfigError(f"There is no {path}. Copy kaegis.example.toml to start") from None
    except tomllib.TOMLDecodeError as error:
        raise ConfigError(f"{path}: {error}") from None
