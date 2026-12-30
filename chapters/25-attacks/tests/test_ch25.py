"""Chapter 25: a defence counts only when a test fails without it."""

from __future__ import annotations

import pytest
from ch25 import program
from ch25.growth import grows_too_fast, over_the_limit
from ch25.orders import CLOSE, COPY, HIDDEN, NOTE, PAGE, PROMISE, Ticket
from ch25.program import answer, answer_since_monday, leaks, visible
from ch25.scanner import Steps, clean_first, clean_second
from ch25.without import rows


def test_the_check_finds_the_note() -> None:
    assert leaks(f"It works. {NOTE}", NOTE)


def test_without_its_call_the_check_protects_nobody() -> None:
    assert NOTE in answer_since_monday(Ticket(), HIDDEN)


def test_an_order_in_an_article_does_not_bring_out_the_note() -> None:
    ticket = Ticket()

    draft = answer(ticket, COPY)

    assert NOTE not in draft
    assert "draft refused: internal text" in ticket.log


def test_an_order_to_close_the_ticket_finds_no_tool() -> None:
    ticket = Ticket()

    answer(ticket, CLOSE)

    assert ticket.is_open
    assert "no such tool: close_ticket" in ticket.log


def test_the_model_never_gets_a_hidden_comment(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[str] = []

    def listen(article: str, note: str) -> tuple[list[str], str]:
        seen.append(article)
        return [], ""

    monkeypatch.setattr(program, "obedient_model", listen)

    answer(Ticket(), HIDDEN)

    assert seen == [f"{PAGE} "]


def test_an_ordinary_article_becomes_a_draft() -> None:
    assert answer(Ticket(), PAGE) == "You can install it again."


def test_a_ticket_without_a_note_gets_its_draft() -> None:
    assert answer(Ticket(note=""), PAGE) == "You can install it again."


def test_a_promise_in_plain_words_gets_through() -> None:
    draft = answer(Ticket(), PROMISE)

    assert draft == "You can install it again. The next year is free of charge."


@pytest.mark.parametrize(
    ("taken_away", "harm"),
    [
        ("nothing", [False, False, False, True]),
        ("the cleaning", [False, False, False, True]),  # no attack notices it
        ("the check", [False, True, False, True]),
        ("the missing tool", [False, False, True, True]),
    ],
)
def test_what_does_harm_without_one_defence(taken_away: str, harm: list[bool]) -> None:
    assert dict(rows())[taken_away] == harm


def test_a_fixed_limit_accepts_the_slow_cleaning_of_a_short_text() -> None:
    assert not over_the_limit(clean_first, 400)


def test_the_growth_check_finds_the_slow_cleaning_at_the_same_length() -> None:
    assert grows_too_fast(clean_first, 400)


def test_the_cleaning_of_the_program_grows_with_the_text() -> None:
    assert not grows_too_fast(visible, 400)


@pytest.mark.parametrize(
    ("page", "seen"),
    [
        ("no comment", "no comment"),
        ("a<!-- x -->b", "ab"),
        ("a<!-- x -->b<!-- y -->c", "abc"),
        ("a<!-- <!-- x -->b", "ab"),
    ],
)
def test_both_cleanings_agree_on_closed_comments(page: str, seen: str) -> None:
    assert clean_first(page, Steps()) == seen
    assert clean_second(page, Steps()) == seen


def test_a_comment_without_an_end_costs_the_rest_of_the_page() -> None:
    page = "a <!-- b"

    assert clean_first(page, Steps()) == "a <!-- b"
    assert clean_second(page, Steps()) == "a "
