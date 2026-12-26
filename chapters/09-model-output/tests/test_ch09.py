"""Chapter 9: what a check of an answer finds, and what it cannot find."""

from __future__ import annotations

import json

import pytest
from ch09.answers import ANSWERS, TICKET
from ch09.checks import missing, missing_loose, not_our_articles, remark
from ch09.demo import ARTICLE_IDS, EVIDENCE, KNOWN, second
from ch09.proposal import RefusedAnswer, parse
from ch09.waiting import EVENTS, NOW, fill, waited_minutes

# The shape


def test_an_unknown_field_is_refused() -> None:
    with pytest.raises(RefusedAnswer, match="waited_minutes"):
        parse(ANSWERS["own arithmetic"], ARTICLE_IDS)


def test_an_unknown_topic_is_refused() -> None:
    answer = json.dumps({"topic": "weather", "text": "Sunny.", "article": "KB-12"})

    with pytest.raises(RefusedAnswer, match="unknown topic"):
        parse(answer, ARTICLE_IDS)


def test_an_article_that_we_did_not_supply_is_refused() -> None:
    answer = json.dumps({"topic": "export", "text": "Yes.", "article": "KB-99"})

    with pytest.raises(RefusedAnswer, match="unknown article"):
        parse(answer, ARTICLE_IDS)


@pytest.mark.parametrize("answer", ["Sorry.", "5"])
def test_an_answer_without_the_agreed_shape_is_refused(answer: str) -> None:
    with pytest.raises(RefusedAnswer, match="not"):
        parse(answer, ARTICLE_IDS)


def test_a_value_of_another_type_is_refused() -> None:
    answer = json.dumps({"topic": "export", "text": 5, "article": "KB-12"})

    with pytest.raises(RefusedAnswer, match="not a text"):
        parse(answer, ARTICLE_IDS)


# The values


def test_a_loose_search_accepts_the_beginning_of_another_id() -> None:
    assert missing_loose("See KB-1.", EVIDENCE) == []


def test_a_whole_id_must_be_in_the_evidence() -> None:
    assert missing("See KB-1.", EVIDENCE) == ["KB-1"]


def test_an_invented_article_is_stopped() -> None:
    assert second(ANSWERS["invented article"]) == "stopped"


def test_a_value_after_a_line_break_is_found() -> None:
    """In the raw JSON, the break is written as backslash and n, and hides the value."""
    text = "Follow the steps:\nKB-77."
    answer = json.dumps({"topic": "export", "text": text, "article": "KB-12"})

    assert missing(answer, EVIDENCE) == []
    assert second(answer) == "stopped"


def test_an_article_that_only_the_customer_named_is_stopped() -> None:
    assert missing("See KB-99.", EVIDENCE) == []
    assert not_our_articles("See KB-99.", KNOWN) == ["KB-99"]


def test_an_error_code_of_the_customer_may_be_repeated() -> None:
    evidence = f"I see ERR-500. {KNOWN}"

    assert missing("You see ERR-500.", evidence) == []
    assert not_our_articles("You see ERR-500.", KNOWN) == []


def test_code_adds_up_only_the_time_that_we_caused() -> None:
    assert waited_minutes(EVENTS, NOW) == 95


def test_code_puts_the_number_into_the_text() -> None:
    assert fill("You have waited {waited}.", 95) == "You have waited 95 minutes."


def test_an_unknown_gap_never_reaches_the_draft() -> None:
    with pytest.raises(ValueError, match="gap"):
        fill("Your refund is {amount}.", 95)


# The limits


def test_the_opposite_of_an_article_passes_every_check() -> None:
    assert second(ANSWERS["opposite of the article"]) == "passes"


def test_the_colleague_reads_what_was_not_checked() -> None:
    draft = parse(ANSWERS["opposite of the article"], ARTICLE_IDS)
    text = remark(f"{draft.text} {draft.article}", TICKET, KNOWN)

    assert text.startswith("Found in our articles: KB-12.")
    assert text.endswith("Not checked: the meaning.")


def test_the_colleague_reads_what_only_the_customer_named() -> None:
    text = remark("You see ERR-500.", "I see ERR-500.", KNOWN)

    assert "Found in our articles: nothing." in text
    assert "Named only by the customer: ERR-500." in text


def test_the_name_of_a_standard_is_a_false_alarm() -> None:
    assert missing("Save the file as UTF-8.", EVIDENCE) == ["UTF-8"]


def test_an_answer_that_is_nested_too_deeply_is_refused() -> None:
    with pytest.raises(RefusedAnswer):
        parse("[" * 200_000, ARTICLE_IDS)
