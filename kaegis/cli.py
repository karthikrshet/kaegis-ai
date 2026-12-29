"""The command line: `kaegis serve`, `kaegis key`, `kaegis audit`."""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation

from kaegis.config import ConfigError, load
from kaegis.store import Store


def dollars(text: str) -> int:
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise argparse.ArgumentTypeError(f"{text} is not an amount") from None
    if not value.is_finite() or value < 0:
        raise argparse.ArgumentTypeError("a budget cannot be negative")
    return int(value * 1_000_000)


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kaegis", description=__doc__)
    parser.add_argument("--db", default="kaegis.db", help="the database file (kaegis.db)")
    commands = parser.add_subparsers(dest="command", required=True)

    serve = commands.add_parser("serve", help="start the gateway")
    serve.add_argument("--config", default="kaegis.toml")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8080)

    add = commands.add_parser("key", help="make a key for an app")
    add.add_argument("name")
    group = add.add_mutually_exclusive_group(required=True)
    group.add_argument("--budget", type=dollars, metavar="USD", help="the most it may spend in a month")
    group.add_argument("--revoke", action="store_true")

    audit = commands.add_parser("audit", help="print the log, or check it")
    audit.add_argument("--verify", action="store_true")

    options = parser.parse_args(arguments)
    store = Store(options.db)
    if options.command == "key":
        return _key(store, options)
    if options.command == "audit":
        return _audit(store, options.verify)

    import uvicorn

    from kaegis.app import create_app

    try:
        app = create_app(load(options.config), store)
    except ConfigError as error:
        print(error, file=sys.stderr)
        return 2
    uvicorn.run(app, host=options.host, port=options.port)
    return 0


def _key(store: Store, options: argparse.Namespace) -> int:
    if options.revoke:
        done = store.revoke_key(options.name)
        print("Revoked" if done else f"There is no active key called {options.name}", file=None if done else sys.stderr)
        return 0 if done else 1
    try:
        print(store.add_key(options.name, options.budget))
    except Exception as error:
        if "UNIQUE" not in str(error):
            raise
        print(f"There is already a key called {options.name}", file=sys.stderr)
        return 1
    print("Save it now. It is not shown again.", file=sys.stderr)
    return 0


def _audit(store: Store, verify: bool) -> int:
    if not verify:
        for entry in store.entries():
            print(json.dumps(entry))
        return 0
    good, bad, last = store.verify()
    if bad is not None:
        print(f"Line {bad} was changed, or a line before it is missing", file=sys.stderr)
        return 1
    print(f"{good} lines, none changed. Last hash: {last}")
    return 0
