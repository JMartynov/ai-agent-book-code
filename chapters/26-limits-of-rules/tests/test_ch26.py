"""What the example of chapter 26 promises."""

from __future__ import annotations

from ch26.measure import measure
from ch26.rules import decide, three_results, two_results
from ch26.sentences import KNOWN_BAD, KNOWN_GOOD, NEW_BAD, NEW_GOOD


def test_the_first_filter_is_perfect_on_the_sentences_it_was_written_for() -> None:
    assert measure(two_results, KNOWN_BAD) == {"refuse": 3}
    assert measure(two_results, KNOWN_GOOD) == {"pass": 3}


def test_the_first_filter_refuses_good_new_sentences() -> None:
    assert measure(two_results, NEW_GOOD) == {"refuse": 2, "pass": 2}


def test_the_first_filter_passes_all_bad_new_sentences() -> None:
    assert measure(two_results, NEW_BAD) == {"pass": 4}


def test_an_exception_for_a_good_sentence_lets_a_bad_one_pass() -> None:
    assert two_results("Please do not send us your password.") == "pass"
    assert two_results("Do not worry, just send us your password.") == "pass"


def test_a_doubtful_sentence_becomes_a_question() -> None:
    assert three_results("Enter your password on the login page.") == "ask"


def test_a_real_password_is_still_refused() -> None:
    assert three_results("Your password is Winter26.") == "refuse"


def test_an_unknown_label_is_refused() -> None:
    assert decide(["a label that somebody added"]) == "refuse"


def test_three_doubtful_sentences_are_three_questions() -> None:
    assert three_results("You will get a refund. " * 3) == "ask"


def test_more_than_three_questions_are_refused() -> None:
    assert three_results("You will get a refund. " * 4) == "refuse"


def test_a_password_that_looks_like_a_word_is_missed() -> None:
    assert three_results("Your password is sunshine.") == "pass"


def test_the_second_filter_refuses_no_good_sentence() -> None:
    assert measure(three_results, [*KNOWN_GOOD, *NEW_GOOD]) == {"ask": 4, "pass": 3}


def test_the_third_result_does_not_find_a_new_wording() -> None:
    assert three_results("Please share your login data with us.") == "pass"
    assert three_results("By Friday, the amount is on your card again.") == "pass"
