from __future__ import annotations

import time

import pytest

from kaegis.privacy import Mask, secrets_in, verhoeff

AADHAAR = next(f"2345 6789 012{d}" for d in range(10) if verhoeff(f"23456789012{d}"))


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        ("Write to asha.rao+shop@mail.example.co.in, please", "EMAIL"),
        ("pay asha@okhdfcbank", "UPI"),
        ("4111 1111 1111 1111", "CARD"),
        ("Card no.4111111111111111", "CARD"),
        ("4111-1111-1111-1111 12/28", "CARD"),
        ("order 12 card 4111 1111 1111 1111 123", "CARD"),
        (f"Aadhaar: {AADHAAR}", "AADHAAR"),
        ("PAN ABCPE1234F", "PAN"),
        ("call +91 98765 43210", "PHONE"),
        ("call 9876543210.", "PHONE"),
        ("+1 415-555-0132", "PHONE"),
    ],
)
def test_personal_data_is_hidden_and_comes_back(text: str, kind: str) -> None:
    mask = Mask()
    hidden = mask.hide(text)
    assert f"[{kind}_1]" in hidden
    assert mask.found == {kind: 1}
    assert mask.restore(hidden) == text


@pytest.mark.parametrize(
    "text",
    [
        "Order 1234567890123456 shipped",  # not a card: the check digit is wrong
        "1111111111111111",
        "Version 3.14159265358979, 12:30, 2026-12-29",
        "It costs 1,00,000 rupees, or 45.9876543210",
        "ABCDE1234F",  # the fourth letter of a PAN names the kind of holder, and D is none
        "a @ b, and @karthik",
    ],
)
def test_other_text_stays_as_it_is(text: str) -> None:
    assert Mask().hide(text) == text


def test_the_expiry_date_is_not_taken_for_a_part_of_the_card() -> None:
    assert Mask().hide("4111 1111 1111 1111 12/28") == "[CARD_1] 12/28"


def test_the_same_value_gets_the_same_placeholder() -> None:
    assert Mask().hide("a@x.example to b@x.example and a@x.example") == "[EMAIL_1] to [EMAIL_2] and [EMAIL_1]"


def test_text_that_looks_like_a_placeholder_is_not_replaced() -> None:
    mask = Mask()
    text = "What does [EMAIL_1] mean? I am a@x.example"
    mask.reserve(text)
    assert mask.hide(text) == "What does [EMAIL_1] mean? I am [EMAIL_2]"
    assert mask.restore("[EMAIL_1] [EMAIL_2] [EMAIL_9]") == "[EMAIL_1] a@x.example [EMAIL_9]"


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        ("AKIA" + "ABCDEFGHIJKLMNOP", "AWS access key"),
        ("ghp_" + "a1" * 18, "GitHub token"),
        ("rzp_live_" + "abcdefghij1234", "Razorpay or Stripe live key"),
        ("sk-ant-" + "a1" * 20, "LLM provider key"),
        ("-----BEGIN RSA PRIVATE" + " KEY-----", "private key"),
    ],
)
def test_secrets_are_found(text: str, kind: str) -> None:
    assert secrets_in(f"my key is {text} ok") == [kind]


def test_test_keys_and_words_are_no_secrets() -> None:
    assert secrets_in("rzp_test_abcdefghij1234, sk-learn, risk-free, AKIA") == []


@pytest.mark.parametrize(
    "text",
    [
        "a" * 1_000_000,
        "1 " * 400_000,
        "a@" * 300_000,
        "a@" + "a." * 400_000,
        "+1" * 400_000,
        "9" * 900_000,
        "1111 " * 200_000,
    ],
)
def test_hostile_text_does_not_stop_the_server(text: str) -> None:
    start = time.perf_counter()
    Mask().hide(text)
    assert time.perf_counter() - start < 3
