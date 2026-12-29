"""
Finds personal data and secrets in text.

Personal data is replaced by a placeholder before the text leaves, and put back into the answer.
A secret stops the request, because a key that was pasted into a chat has to be replaced anyway.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable


def luhn(digits: str) -> bool:
    total = 0
    for index, char in enumerate(reversed(digits)):
        value = int(char) * (2 if index % 2 else 1)
        total += value - 9 if value > 9 else value
    return total % 10 == 0


# The multiplication and permutation tables of the Verhoeff algorithm, which Aadhaar numbers use.
_D = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 0, 6, 7, 8, 9, 5], [2, 3, 4, 0, 1, 7, 8, 9, 5, 6],
    [3, 4, 0, 1, 2, 8, 9, 5, 6, 7], [4, 0, 1, 2, 3, 9, 5, 6, 7, 8], [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
    [6, 5, 9, 8, 7, 1, 0, 4, 3, 2], [7, 6, 5, 9, 8, 2, 1, 0, 4, 3], [8, 7, 6, 5, 9, 3, 2, 1, 0, 4],
    [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
]  # fmt: skip
_P = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 5, 7, 6, 2, 8, 3, 0, 9, 4], [5, 8, 0, 3, 7, 9, 6, 1, 4, 2],
    [8, 9, 1, 6, 0, 4, 3, 5, 2, 7], [9, 4, 5, 3, 1, 2, 6, 8, 7, 0], [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
    [2, 7, 9, 3, 8, 0, 6, 4, 1, 5], [7, 0, 4, 6, 9, 1, 3, 2, 5, 8],
]  # fmt: skip


def verhoeff(digits: str) -> bool:
    check = 0
    for index, char in enumerate(reversed(digits)):
        check = _D[check][_P[index % 8][int(char)]]
    return check == 0


def _digits(text: str) -> str:
    return re.sub(r"\D", "", text)


def _card_spans(run: str) -> list[tuple[int, int]]:
    """
    Card numbers inside a run of digits. In "4111 1111 1111 1111 12/28", the 12 is not part of the
    number, so every group of digits may be the last one. The first group has at least four digits.
    """
    groups = [(match.start(), match.end()) for match in re.finditer(r"\d+", run)]
    spans: list[tuple[int, int]] = []
    first = 0
    while first < len(groups):
        start, end = groups[first]
        digits, found = "", None
        if end - start >= 4:
            for last in range(first, len(groups)):
                digits += run[groups[last][0] : groups[last][1]]
                if len(digits) > 19:
                    break
                if len(digits) >= 13 and len(set(digits)) > 1 and luhn(digits):
                    found = last
        if found is not None:
            spans.append((start, groups[found][1]))
            first = found
        first += 1
    return spans


_CARD_RUN = re.compile(r"(?<!\w)(?<!\d\.)\d(?:[ -]?\d){12,}(?!\w)")

# A short beginning and a limit for every repetition keep the time linear, also for hostile text.
_EMAIL = r"(?<![\w.+-])[\w.+-]+@[A-Za-z0-9](?:[A-Za-z0-9.-]{0,250}[A-Za-z0-9])?\.[A-Za-z]{2,24}(?![\w-])"
_AADHAAR = r"(?<!\w)(?<!\d\.)[2-9]\d{3}[ -]?\d{4}[ -]?\d{4}(?!\w)"
_PHONE = r"(?<!\w)(?<!\d\.)(?:\+\d{1,3}[ -]?(?:\d[ -]?){7,11}\d|0?[6-9]\d{4}[ -]?\d{5})(?!\w)"
PERSONAL: list[tuple[str, re.Pattern[str], Callable[[str], bool]]] = [
    ("EMAIL", re.compile(_EMAIL), lambda _: True),
    ("UPI", re.compile(r"(?<![\w.+-])[\w.-]{2,256}@[A-Za-z][A-Za-z0-9]{1,63}(?![\w.@-])"), lambda _: True),
    ("AADHAAR", re.compile(_AADHAAR), lambda text: verhoeff(_digits(text))),
    ("PAN", re.compile(r"\b[A-Z]{3}[ABCFGHLJPT][A-Z]\d{4}[A-Z]\b", re.IGNORECASE), lambda _: True),
    ("PHONE", re.compile(_PHONE), lambda _: True),
]

SECRETS: list[tuple[str, re.Pattern[str]]] = [
    ("private key", re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,})")),
    ("Slack token", re.compile(r"\bxox[abeprs]-[A-Za-z0-9-]{10,}")),
    ("Razorpay or Stripe live key", re.compile(r"\b(?:rzp|sk|rk)_live_[A-Za-z0-9]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}")),
    ("LLM provider key", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,}")),
]


def secrets_in(text: str) -> list[str]:
    """The kinds of secrets in the text. Never the secrets themselves."""
    return [kind for kind, pattern in SECRETS if pattern.search(text)]


class Mask:
    """Placeholders for one request. The same value always gets the same one, so the text still makes sense."""

    def __init__(self) -> None:
        self._by_value: dict[tuple[str, str], str] = {}
        self._by_placeholder: dict[str, str] = {}
        self._taken: set[str] = set()

    @property
    def found(self) -> dict[str, int]:
        return dict(Counter(kind for kind, _ in self._by_value))

    def reserve(self, text: str) -> None:
        """Text that already looks like a placeholder must not be replaced in the answer."""
        self._taken.update(re.findall(r"\[[A-Z]+_\d+\]", text))

    def _placeholder(self, kind: str, value: str) -> str:
        if (kind, value) not in self._by_value:
            number = 1
            while f"[{kind}_{number}]" in self._taken:
                number += 1
            placeholder = f"[{kind}_{number}]"
            self._taken.add(placeholder)
            self._by_value[kind, value] = placeholder
            self._by_placeholder[placeholder] = value
        return self._by_value[kind, value]

    def _hide_cards(self, match: re.Match[str]) -> str:
        run, result, end = match[0], "", 0
        for start, stop in _card_spans(run):
            result += run[end:start] + self._placeholder("CARD", run[start:stop])
            end = stop
        return result + run[end:]

    def hide(self, text: str) -> str:
        text = _CARD_RUN.sub(self._hide_cards, text)
        for kind, pattern, is_real in PERSONAL:

            def replace(match: re.Match[str], kind: str = kind, is_real: Callable[[str], bool] = is_real) -> str:
                return self._placeholder(kind, match[0]) if is_real(match[0]) else match[0]

            text = pattern.sub(replace, text)
        return text

    def restore(self, text: str) -> str:
        return re.sub(r"\[[A-Z]+_\d+\]", lambda match: self._by_placeholder.get(match[0], match[0]), text)
