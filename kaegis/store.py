"""Keys, budgets and the audit log, in one SQLite file. Money is whole millionths of a dollar."""

from __future__ import annotations

import hashlib
import json
import secrets
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS keys (
  name TEXT PRIMARY KEY, hash TEXT NOT NULL UNIQUE, monthly_budget INTEGER NOT NULL CHECK (monthly_budget >= 0),
  active INTEGER NOT NULL DEFAULT 1
) STRICT;
CREATE TABLE IF NOT EXISTS calls (
  id INTEGER PRIMARY KEY, key TEXT NOT NULL REFERENCES keys(name), month TEXT NOT NULL,
  cost INTEGER NOT NULL CHECK (cost >= 0), settled INTEGER NOT NULL DEFAULT 0
) STRICT;
CREATE INDEX IF NOT EXISTS calls_by_month ON calls(key, month);
CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY, entry TEXT NOT NULL, hash TEXT NOT NULL) STRICT;
"""
START = "0" * 64


class OverBudget(Exception):
    pass


@dataclass(frozen=True)
class Key:
    name: str
    monthly_budget: int


def _hash(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def _month() -> str:
    return datetime.now(UTC).strftime("%Y-%m")


class Store:
    def __init__(self, path: str | Path) -> None:
        self.path = str(path)
        with self._connect() as db:
            db.execute("PRAGMA journal_mode = WAL")
            db.executescript(SCHEMA)

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        db = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        db.execute("PRAGMA foreign_keys = ON")
        try:
            yield db
        finally:
            db.close()

    @contextmanager
    def _write(self) -> Iterator[sqlite3.Connection]:
        """One writer at a time: nobody can read a budget between our reading and our writing of it."""
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                yield db
            except BaseException:
                db.execute("ROLLBACK")
                raise
            db.execute("COMMIT")

    def add_key(self, name: str, monthly_budget: int) -> str:
        """Returns the key. It is shown once, and only its hash is kept."""
        key = f"kg_{secrets.token_urlsafe(32)}"
        with self._write() as db:
            db.execute(
                "INSERT INTO keys (name, hash, monthly_budget) VALUES (?, ?, ?)", (name, _hash(key), monthly_budget)
            )
        return key

    def revoke_key(self, name: str) -> bool:
        with self._write() as db:
            return db.execute("UPDATE keys SET active = 0 WHERE name = ? AND active = 1", (name,)).rowcount == 1

    def find_key(self, key: str) -> Key | None:
        with self._connect() as db:
            row = db.execute(
                "SELECT name, monthly_budget FROM keys WHERE hash = ? AND active = 1", (_hash(key),)
            ).fetchone()
        return Key(*row) if row else None

    def spent(self, name: str) -> int:
        with self._connect() as db:
            return self._spent(db, name)

    @staticmethod
    def _spent(db: sqlite3.Connection, name: str) -> int:
        row = db.execute(
            "SELECT COALESCE(SUM(cost), 0) FROM calls WHERE key = ? AND month = ?", (name, _month())
        ).fetchone()
        return int(row[0])

    def reserve(self, key: Key, cost: int) -> int:
        """
        Sets the most this call can cost aside before it is made. If the server dies on the way, the
        money stays set aside, because nobody knows whether the provider has already charged for it.
        """
        with self._write() as db:
            if self._spent(db, key.name) + cost > key.monthly_budget:
                raise OverBudget
            cursor = db.execute("INSERT INTO calls (key, month, cost) VALUES (?, ?, ?)", (key.name, _month(), cost))
            return int(cursor.lastrowid or 0)

    def settle(self, call: int, cost: int) -> None:
        with self._write() as db:
            db.execute("UPDATE calls SET cost = ?, settled = 1 WHERE id = ? AND settled = 0", (cost, call))

    def log(self, **entry: Any) -> None:
        """Adds a line. Each one contains the hash of the line before it."""
        text = json.dumps({"at": datetime.now(UTC).isoformat(timespec="milliseconds"), **entry}, sort_keys=True)
        with self._write() as db:
            last = db.execute("SELECT hash FROM audit ORDER BY id DESC LIMIT 1").fetchone()
            db.execute(
                "INSERT INTO audit (entry, hash) VALUES (?, ?)", (text, _hash((last[0] if last else START) + text))
            )

    def entries(self) -> list[dict[str, Any]]:
        with self._connect() as db:
            return [json.loads(row[0]) for row in db.execute("SELECT entry FROM audit ORDER BY id")]

    def verify(self) -> tuple[int, int | None, str]:
        """The number of good lines, the id of the first bad one, and the last good hash."""
        previous, good = START, 0
        with self._connect() as db:
            for number, text, digest in db.execute("SELECT id, entry, hash FROM audit ORDER BY id"):
                if number != good + 1 or digest != _hash(previous + text):
                    return good, good + 1, previous
                previous, good = digest, good + 1
        return good, None, previous
