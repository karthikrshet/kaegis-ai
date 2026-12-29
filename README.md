# Kaegis

[![CI](https://github.com/karthikrshet/kaegis-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/karthikrshet/kaegis-ai/actions/workflows/ci.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

A gateway between your app and an LLM. Personal data never reaches the provider, leaked secrets are stopped, and every app has a budget.

```text
your app      "Tell asha@mail.example her card 4111 1111 1111 1111 expired"
   │
Kaegis        "Tell [EMAIL_1] her card [CARD_1] expired"        ──▶  provider
   │
your app      "Dear asha@mail.example, …"                       ◀──  "Dear [EMAIL_1], …"
```

Your app keeps its OpenAI client. Only the base URL and the key change.

## What it does

| | |
| --- | --- |
| **Hides personal data** | Email addresses, UPI IDs, card, Aadhaar and PAN numbers, phone numbers. Cards and Aadhaar numbers are recognised by their check digit, so an order number stays as it is |
| **Puts it back** | The answer contains the real values again, in text and in tool calls |
| **Stops secrets** | A private key, or a key of AWS, GitHub, Slack, Google, Stripe, Razorpay or an LLM provider, ends the request |
| **Keeps budgets** | The most a call can cost is set aside before it is made. Many requests at the same moment cannot spend more than that together |
| **Tries the next provider** | When one is down or busy. If none can answer, your app gets an error and never an invented answer |
| **Writes a log** | Who asked, how much it cost and what kind of data was hidden. Never the text. A changed line is noticed |

## Start

You need Python 3.11 or newer.

```bash
pip install git+https://github.com/karthikrshet/kaegis-ai
curl -O https://raw.githubusercontent.com/karthikrshet/kaegis-ai/main/kaegis.example.toml
mv kaegis.example.toml kaegis.toml     # put your provider, model and prices in here

kaegis key my-app --budget 20          # prints a key that may spend 20 dollars a month
kaegis serve
```

```python
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="kg_…")
client.chat.completions.create(model="chat", messages=[{"role": "user", "content": "Hello"}])
```

```bash
kaegis audit             # the log
kaegis audit --verify    # was a line changed?
kaegis key my-app --revoke
```

## What it cannot do

- **It does not know names or addresses.** It finds data that has a form. "Asha from Mysuru" goes through.
- **Only text.** An image or a file is refused, because it cannot be checked. So is a field that Kaegis does not know.
- **No streaming yet.** `stream: true` is refused.
- **One server.** Keys, budgets and the log are in one SQLite file.
- **The log shows changes, not who made them.** Somebody who can write the file could also write a new log from the start. Keep the last hash that `--verify` prints somewhere else.
- **Costs come from your price list** in `kaegis.toml` and from the token counts of the provider.

## Work on it

```bash
uv sync
uv run pytest
uv run ruff check . && uv run mypy
```

| File | |
| --- | --- |
| [`privacy.py`](kaegis/privacy.py) | Finds and hides |
| [`app.py`](kaegis/app.py) | The way of a request |
| [`store.py`](kaegis/store.py) | Keys, budgets, log |
| [`config.py`](kaegis/config.py) | Reads `kaegis.toml` |

## History

Version 1 was a design prototype called an "Enterprise AI Operating System". Its agents, compliance scores and search results were fixed sample data. Version 2 is a new program that does one thing, and does it for real.

[Apache 2.0](LICENSE)
