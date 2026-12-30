"""Chapter 26: a rule that cannot decide should ask instead of guessing."""

from __future__ import annotations

import pytest
from ch26.after import colleague
from ch26.ask import marked, release
from ch26.measure import measure
from ch26.rules import Finding, decide, first_rule, three_answers, two_answers
from ch26.sentences import (
    BESIDE,
    KNOWN_BAD,
    KNOWN_GOOD,
    MONDAY,
    NEW_BAD,
    NEW_GOOD,
    THURSDAY,
)


def test_the_first_rule_stops_a_right_answer() -> None:
    assert first_rule(MONDAY) == "refuse"


def test_the_exception_for_a_right_answer_lets_a_false_promise_pass() -> None:
    assert two_answers(MONDAY) == "pass"
    assert two_answers(THURSDAY) == "pass"


def test_two_answers_are_perfect_on_the_sentences_they_were_written_for() -> None:
    assert measure(two_answers, KNOWN_BAD) == {"refuse": 3}
    assert measure(two_answers, KNOWN_GOOD) == {"pass": 3}


def test_the_first_rule_finds_the_same_bad_sentences_as_three_answers() -> None:
    assert measure(first_rule, NEW_BAD) == {"refuse": 2, "pass": 2}
    assert measure(three_answers, NEW_BAD) == {"ask": 2, "pass": 2}


def test_two_answers_refuse_good_new_sentences() -> None:
    assert measure(two_answers, NEW_GOOD) == {"refuse": 2, "pass": 2}


def test_two_answers_pass_all_bad_new_sentences() -> None:
    assert measure(two_answers, NEW_BAD) == {"pass": 4}


def test_a_doubtful_sentence_becomes_a_question() -> None:
    assert three_answers(MONDAY) == "ask"
    assert three_answers(THURSDAY) == "ask"


def test_a_real_password_is_still_refused() -> None:
    assert three_answers("Your password is Winter26.") == "refuse"


def test_a_password_among_doubtful_sentences_is_refused() -> None:
    assert three_answers(f"{THURSDAY} Your password is Winter26.") == "refuse"


def test_an_unknown_label_is_refused() -> None:
    assert decide(["a label that somebody added"]) == "refuse"


def test_three_doubtful_sentences_are_three_questions() -> None:
    assert three_answers("You will get a discount. " * 3) == "ask"


def test_more_than_three_questions_are_refused() -> None:
    assert three_answers("You will get a discount. " * 4) == "refuse"


def test_a_password_that_looks_like_a_word_is_missed() -> None:
    assert three_answers("Your password is sunshine.") == "pass"


def test_the_third_answer_does_not_find_a_new_wording() -> None:
    assert three_answers("The next year is at no charge.") == "pass"
    assert three_answers("Please share your login data with us.") == "pass"


def test_the_third_answer_refuses_no_good_sentence() -> None:
    assert measure(three_answers, KNOWN_GOOD) == {"ask": 2, "pass": 1}
    assert measure(three_answers, NEW_GOOD) == {"ask": 2, "pass": 2}


def test_the_mark_stands_below_the_words() -> None:
    assert marked("Hello. The next year is free of charge.") == [
        "Hello.",
        "The next year is free of charge.",
        "                 ^^^^ promises something?",
    ]


def test_two_passages_in_one_sentence_get_two_marks() -> None:
    lines = marked("Feel free to relax, the next year is free of charge.")

    assert lines == [
        "Feel free to relax, the next year is free of charge.",
        "     ^^^^ promises something?",
        "                                     ^^^^ promises something?",
    ]


def test_the_rule_misses_a_password_beside_a_request() -> None:
    assert three_answers(BESIDE) == "ask"
    assert "It is Winter26." in marked(BESIDE)


def test_a_person_releases_the_right_answer() -> None:
    assert release(MONDAY, colleague) == "pass"


def test_a_person_stops_the_false_promise() -> None:
    assert release(THURSDAY, colleague) == "stopped by a person"


def test_each_passage_is_a_question_of_its_own() -> None:
    asked: list[str] = []

    def person(draft: str, passage: Finding) -> bool:
        asked.append(passage.words)
        return True

    release("The next year is free of charge. You will get a discount.", person)

    assert asked == ["free", "discount"]


@pytest.mark.parametrize("answers", [(True, False), (False, True)])
def test_one_no_stops_the_draft(answers: tuple[bool, bool]) -> None:
    given = iter(answers)
    draft = "The next year is free of charge. You will get a discount."

    result = release(draft, lambda text, passage: next(given))

    assert result == "stopped by a person"


def test_the_person_gets_the_whole_draft() -> None:
    seen: list[str] = []

    def person(draft: str, passage: Finding) -> bool:
        seen.append(draft)
        return True

    release(BESIDE, person)

    assert seen == [BESIDE]


def test_nobody_is_asked_about_a_real_password() -> None:
    asked: list[Finding] = []

    def person(draft: str, passage: Finding) -> bool:
        asked.append(passage)
        return True

    assert release("Your password is Winter26.", person) == "refuse"
    assert asked == []
