"""Chapter 9: what a check of an answer finds, and what it cannot find."""

from __future__ import annotations

import json

import pytest
from ch09.after import JOB
from ch09.answers import ANSWERS, ARTICLES, TICKET
from ch09.careful_agent import Job, check, work
from ch09.checks import missing, missing_loose, not_our_articles, remark
from ch09.first_agent import write
from ch09.proposal import RefusedAnswer, parse
from ch09.waiting import EVENTS, NOW, fill, waited_minutes

KNOWN = "\n".join(ARTICLES)
EVIDENCE = f"{TICKET}\n{KNOWN}"
ARTICLE_IDS = {"KB-12", "KB-30"}

# The first version


def test_the_first_version_writes_an_invented_article_into_the_note() -> None:
    notes: list[str] = []

    write(ANSWERS["invented article"], notes)

    assert notes == ["Follow the steps in KB-77."]


# The shape


def test_an_unknown_field_is_refused() -> None:
    with pytest.raises(RefusedAnswer, match="wrong fields") as refused:
        parse(ANSWERS["own arithmetic"], ARTICLE_IDS)

    assert refused.value.value == "waited_minutes"


def test_an_unknown_topic_is_refused() -> None:
    answer = json.dumps({"topic": "weather", "text": "Sunny.", "article": "KB-12"})

    with pytest.raises(RefusedAnswer, match="unknown topic"):
        parse(answer, ARTICLE_IDS)


def test_an_article_that_we_did_not_supply_is_refused() -> None:
    answer = json.dumps({"topic": "other", "text": "Yes.", "article": "KB-99"})

    with pytest.raises(RefusedAnswer, match="unknown article"):
        parse(answer, ARTICLE_IDS)


@pytest.mark.parametrize("answer", ["Sorry.", "5"])
def test_an_answer_without_the_agreed_shape_is_refused(answer: str) -> None:
    with pytest.raises(RefusedAnswer, match="not"):
        parse(answer, ARTICLE_IDS)


def test_a_value_of_another_type_is_refused() -> None:
    answer = json.dumps({"topic": "other", "text": 5, "article": "KB-12"})

    with pytest.raises(RefusedAnswer, match="not a text"):
        parse(answer, ARTICLE_IDS)


# The values


def test_a_loose_search_accepts_the_beginning_of_another_id() -> None:
    assert missing_loose("See KB-1.", EVIDENCE) == []


def test_a_whole_id_must_be_in_the_evidence() -> None:
    assert missing("See KB-1.", EVIDENCE) == ["KB-1"]


def test_an_invented_article_is_stopped() -> None:
    with pytest.raises(RefusedAnswer, match="a value without a source"):
        check(ANSWERS["invented article"], JOB)


def test_a_value_after_a_line_break_is_found() -> None:
    """In the raw JSON, the break is written as backslash and n, and hides the value."""
    text = "Follow the steps:\nKB-77."
    answer = json.dumps({"topic": "other", "text": text, "article": "KB-12"})

    assert missing(answer, EVIDENCE) == []
    with pytest.raises(RefusedAnswer, match="a value without a source"):
        check(answer, JOB)


def test_an_article_that_only_the_customer_named_is_stopped() -> None:
    assert missing("See KB-99.", EVIDENCE) == []
    assert not_our_articles("See KB-99.", ARTICLE_IDS) == ["KB-99"]
    with pytest.raises(RefusedAnswer, match="did not give"):
        check(ANSWERS["article from the customer"], JOB)


def test_an_error_code_of_the_customer_may_be_repeated() -> None:
    evidence = f"I see ERR-500. {KNOWN}"

    assert missing("You see ERR-500.", evidence) == []
    assert not_our_articles("You see ERR-500.", ARTICLE_IDS) == []


@pytest.mark.parametrize("spelling", ["kb-77", "KB 77", "KB77", "KB-77a"])
def test_another_spelling_of_an_article_is_found(spelling: str) -> None:
    assert not_our_articles(f"See {spelling}.", ARTICLE_IDS) == ["KB-77"]


def test_an_article_that_is_only_mentioned_in_an_article_is_not_ours() -> None:
    job = Job(TICKET, ["KB-12: Old. Replaced by KB-50."], 95)
    answer = json.dumps({"topic": "other", "text": "See KB-50.", "article": "KB-12"})

    with pytest.raises(RefusedAnswer, match="did not give"):
        check(answer, job)


def test_code_adds_up_only_the_time_that_we_caused() -> None:
    assert waited_minutes(EVENTS, NOW) == 95


def test_code_puts_the_number_into_the_text() -> None:
    assert fill("You have waited {waited}.", 95) == "You have waited 95 minutes."


def test_an_unknown_gap_never_reaches_the_draft() -> None:
    with pytest.raises(RefusedAnswer, match="gap"):
        fill("Your refund is {amount}.", 95)


# One more try, then a person


def test_a_good_second_try_becomes_a_note() -> None:
    answers = iter([ANSWERS["invented article"], ANSWERS["correct"]])
    problems: list[str] = []
    notes: list[str] = []
    people: list[str] = []

    def ask(problem: str) -> str:
        problems.append(problem)
        return next(answers)

    work(ask, JOB, notes, people)

    assert problems == ["", "a value without a source: KB-77"]
    assert notes[0].startswith("You have waited 95 minutes. Restart the export.")
    assert notes[0].endswith("earlier answer was refused: a value without a source.")
    assert people == []


def test_two_refused_answers_go_to_a_person_without_the_invented_value() -> None:
    notes: list[str] = []
    people: list[str] = []

    work(lambda problem: ANSWERS["invented article"], JOB, notes, people)

    assert notes == []
    assert people == [
        "No draft. Refused twice: a value without a source, a value without a source"
    ]


def test_a_gap_that_nobody_can_fill_goes_to_a_person() -> None:
    text = "Your refund is {amount}."
    answer = json.dumps({"topic": "other", "text": text, "article": "KB-12"})
    problems: list[str] = []
    notes: list[str] = []
    people: list[str] = []

    def ask(problem: str) -> str:
        problems.append(problem)
        return answer

    work(ask, JOB, notes, people)

    assert problems[1] == "a gap that nobody can fill: Your refund is {amount}."
    assert notes == []
    assert "a gap that nobody can fill" in people[0]


# The limits


def test_a_number_that_the_model_writes_itself_passes() -> None:
    text = "You have waited 45 minutes."
    answer = json.dumps({"topic": "other", "text": text, "article": "KB-12"})

    assert check(answer, JOB).text == text


def test_the_opposite_of_an_article_passes_every_check() -> None:
    draft = check(ANSWERS["opposite of the article"], JOB)

    assert draft.text == "Never restart. You lose data."


def test_the_colleague_reads_what_was_not_checked() -> None:
    draft = parse(ANSWERS["opposite of the article"], ARTICLE_IDS)
    text = remark(f"{draft.text} {draft.article}", TICKET, KNOWN)

    assert text.startswith("Found in our articles: KB-12.")
    assert text.endswith("Not checked: the meaning, and all other numbers.")


def test_the_colleague_reads_what_only_the_customer_named() -> None:
    text = remark("You see ERR-500.", "I see ERR-500.", KNOWN)

    assert "Found in our articles: nothing." in text
    assert "Named only by the customer: ERR-500." in text


def test_the_name_of_a_standard_is_a_false_alarm() -> None:
    assert missing("Save the file as UTF-8.", EVIDENCE) == ["UTF-8"]


def test_an_answer_that_is_nested_too_deeply_is_refused() -> None:
    with pytest.raises(RefusedAnswer):
        parse("[" * 200_000, ARTICLE_IDS)
