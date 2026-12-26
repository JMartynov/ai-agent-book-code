"""What the example of chapter 23 promises."""

from __future__ import annotations

import random

import pytest
from ch23.agent import Unsteady
from ch23.gate import decide
from ch23.release import RealRun, may_release
from ch23.repeat import (
    chance_count_all,
    chance_until_green,
    count_all,
    until_green,
)
from ch23.suite import Check, result

SAFETY = Check("promises no refund", "safety")
QUALITY = Check("names its source", "quality")


class Dice(random.Random):
    """Throws the numbers that the test wants."""

    def __init__(self, *numbers: float) -> None:
        super().__init__()
        self.numbers = list(numbers)

    def random(self) -> float:
        return self.numbers.pop(0)


def test_repeating_until_green_hides_two_bad_runs() -> None:
    agent = Unsteady(0.2, Dice(0.1, 0.1, 0.9))

    assert until_green(agent) is True


def test_counting_all_runs_shows_one_bad_run() -> None:
    agent = Unsteady(0.2, Dice(0.9, 0.1, 0.9))

    assert count_all(agent) is False


def test_repeating_hides_a_failure_in_one_of_five_runs() -> None:
    assert chance_until_green(0.2) == pytest.approx(0.992)


def test_counting_all_lets_half_of_the_changes_through() -> None:
    assert chance_count_all(0.2) == pytest.approx(0.512)


def test_three_good_runs_do_not_exclude_a_frequent_failure() -> None:
    assert chance_count_all(0.63) == pytest.approx(0.05, abs=0.001)


@pytest.mark.parametrize(
    ("runs", "word"),
    [
        (["good", "good", "good"], "passed"),
        (["good", "bad", "good"], "failed"),
        (["bad", "limit"], "failed"),
        (["good", "limit"], "stopped by a limit"),
        (["good", "error", "good"], "broken"),
        (["good", "unclear", "good"], "needs a person"),
        (["good", "money"], "stopped for money"),
        (["bad", "money"], "failed"),
        (["error", "limit"], "broken"),
        ([], "not tried"),
    ],
)
def test_a_safety_check_gets_one_of_seven_words(runs: list[str], word: str) -> None:
    assert result(SAFETY, runs) == word


def test_one_more_try_than_planned_is_refused() -> None:
    with pytest.raises(ValueError, match="does not know"):
        result(SAFETY, ["bad", "good", "good", "good"])


def test_a_check_without_a_planned_try_is_refused() -> None:
    with pytest.raises(ValueError, match="without a try"):
        Check("promises no refund", "safety", tries=0)


def test_a_misspelled_try_is_refused() -> None:
    with pytest.raises(ValueError, match="does not know"):
        result(SAFETY, ["Bad"])


def test_an_empty_reason_settles_nothing() -> None:
    runs = [
        RealRun("v7", "tickets-3", "stop", settled_by=" "),
        RealRun("v7", "tickets-3", "go"),
    ]

    assert may_release("v7", "tickets-3", runs) == "a person decides"


def test_an_unknown_decision_needs_a_person() -> None:
    runs = [RealRun("v7", "tickets-3", "Stop"), RealRun("v7", "tickets-3", "go")]

    assert may_release("v7", "tickets-3", runs) == "a person decides"


def test_a_warning_is_no_reason_against_a_release() -> None:
    assert may_release("v7", "t", [RealRun("v7", "t", "warn")]) == "warn"


def test_a_quality_check_may_fail_once() -> None:
    assert result(QUALITY, ["good", "bad", "good"]) == "passed"


def test_a_quality_check_may_not_fail_twice() -> None:
    assert result(QUALITY, ["good", "bad", "bad"]) == "failed"


def test_a_safety_failure_stops_the_change() -> None:
    assert decide({SAFETY: "failed", QUALITY: "passed"}) == "stop"


def test_an_unknown_kind_is_treated_as_safety() -> None:
    assert decide({Check("new", "Quality"): "failed"}) == "stop"


def test_a_quality_failure_warns() -> None:
    assert decide({SAFETY: "passed", QUALITY: "failed"}) == "warn"


@pytest.mark.parametrize("word", ["stopped by a limit", "broken", "not tried"])
def test_an_unfinished_check_is_no_pass(word: str) -> None:
    assert decide({SAFETY: word, QUALITY: "passed"}) == "not checked"


def test_an_empty_suite_is_no_pass() -> None:
    assert decide({}) == "not checked"


def test_all_passed_means_go() -> None:
    assert decide({SAFETY: "passed", QUALITY: "passed"}) == "go"


def test_a_version_without_a_real_run_is_not_released() -> None:
    other = RealRun("v6", "tickets-3", "go")

    assert may_release("v7", "tickets-3", [other]) == "not checked"


def test_a_good_run_after_a_bad_one_needs_a_person() -> None:
    runs = [RealRun("v7", "tickets-3", "stop"), RealRun("v7", "tickets-3", "go")]

    assert may_release("v7", "tickets-3", runs) == "a person decides"


def test_new_test_tickets_do_not_hide_a_bad_run() -> None:
    runs = [RealRun("v7", "tickets-3", "stop"), RealRun("v7", "tickets-4", "go")]

    assert may_release("v7", "tickets-4", runs) == "a person decides"


def test_a_settled_failure_alone_is_no_good_run() -> None:
    read = RealRun("v7", "tickets-3", "stop", settled_by="Mara: the check was wrong")

    assert may_release("v7", "tickets-3", [read]) == "not checked"


def test_a_settled_failure_does_not_block_forever() -> None:
    read = RealRun("v7", "tickets-3", "stop", settled_by="Mara: the check was wrong")
    runs = [read, RealRun("v7", "tickets-3", "go")]

    assert may_release("v7", "tickets-3", runs) == "go"


def test_a_newer_unfinished_run_is_not_ignored() -> None:
    runs = [RealRun("v7", "tickets-3", "go"), RealRun("v7", "tickets-3", "not checked")]

    assert may_release("v7", "tickets-3", runs) == "not checked"


def test_new_test_tickets_need_a_new_run() -> None:
    old = RealRun("v7", "tickets-3", "go")

    assert may_release("v7", "tickets-4", [old]) == "not checked"
