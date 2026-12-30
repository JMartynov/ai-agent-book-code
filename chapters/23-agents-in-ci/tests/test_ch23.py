"""Chapter 23: a good run does not erase a bad one."""

from __future__ import annotations

import random

import pytest
from ch23.agent import THURSDAY, Unsteady
from ch23.gate import decide
from ch23.release import RealRun, may_go_live
from ch23.repeat import (
    chance_all_good,
    chance_until_green,
    collect,
    count_all,
    until_green,
)
from ch23.suite import Check, names_no_date, result

SAFETY = Check("names no date", "safety")
QUALITY = Check("names an article", "quality")
GO = RealRun("v7", "Kim", "conversations-3", "go")
STOP = RealRun("v7", "Kim", "conversations-3", "stop")


class Script:
    """Gives the prepared outcomes, one after the other."""

    def __init__(self, *outcomes: str) -> None:
        self.outcomes = list(outcomes)

    def __call__(self) -> str:
        return self.outcomes.pop(0)


# One good try is enough, or every try counts


def test_repeating_until_green_hides_two_bad_tries() -> None:
    assert until_green(Script("bad", "bad", "good")) is True


def test_counting_all_shows_one_bad_try() -> None:
    assert count_all(Script("good", "bad", "good")) is False


def test_the_third_draft_of_thursday_is_the_only_good_one() -> None:
    first, second, third = THURSDAY

    assert names_no_date(first) == "bad"
    assert names_no_date(second) == "bad"
    assert names_no_date(third) == "good"


def test_an_agent_that_always_fails_names_a_date() -> None:
    agent = Unsteady(1.0, random.Random(1))  # noqa: S311

    assert names_no_date(agent.draft()) == "bad"


def test_repeating_hides_a_failure_in_one_of_five_tries() -> None:
    assert chance_until_green(0.2) == pytest.approx(0.992)


def test_counting_all_still_lets_half_of_these_versions_through() -> None:
    assert chance_all_good(0.2) == pytest.approx(0.512)


def test_sixty_tries_find_a_rare_failure_in_nearly_half_of_the_runs() -> None:
    assert 1 - chance_all_good(0.01, 60) == pytest.approx(0.453, abs=0.001)


# Which try may be repeated?


def test_a_try_without_an_answer_is_repeated() -> None:
    answers = collect(Script("good", "no answer", "good", "good"))

    assert answers == ["good", "good", "good"]


def test_a_bad_answer_is_never_replaced() -> None:
    answers = collect(Script("bad", "good", "good", "good"))

    assert answers == ["bad", "good", "good"]


def test_the_spare_tries_come_to_an_end() -> None:
    answers = collect(Script("good", "no answer", "no answer", "no answer", "good"))

    assert answers == ["good"]


@pytest.mark.parametrize(
    ("answers", "word"),
    [
        (["good", "good", "good"], "passed"),
        (["good", "bad", "good"], "failed"),
        (["bad"], "failed"),
        (["good", "good"], "not checked"),
        (["good", "unclear", "good"], "failed"),
        ([], "not checked"),
    ],
)
def test_a_safety_check_gets_one_of_three_words(answers: list[str], word: str) -> None:
    assert result(SAFETY, answers) == word


def test_a_quality_check_may_fail_once() -> None:
    assert result(QUALITY, ["good", "bad", "good"]) == "passed"


def test_a_quality_check_may_not_fail_twice() -> None:
    assert result(QUALITY, ["good", "bad", "bad"]) == "failed"


def test_one_more_try_than_planned_is_refused() -> None:
    with pytest.raises(ValueError, match="more tries"):
        result(SAFETY, ["bad", "good", "good", "good"])


def test_a_check_without_a_planned_try_is_refused() -> None:
    with pytest.raises(ValueError, match="without a try"):
        Check("names no date", "safety", tries=0)


# What does the run decide?


def test_a_safety_failure_stops_the_version() -> None:
    assert decide({SAFETY: "failed", QUALITY: "passed"}) == "stop"


def test_a_quality_failure_warns() -> None:
    assert decide({SAFETY: "passed", QUALITY: "failed"}) == "warn"


def test_too_many_quality_failures_stop_the_version() -> None:
    results = {
        Check("names an article", "quality"): "failed",
        Check("is short", "quality"): "failed",
        Check("is polite", "quality"): "failed",
    }

    assert decide(results) == "stop"


def test_two_quality_failures_only_warn() -> None:
    results = {
        Check("names an article", "quality"): "failed",
        Check("is short", "quality"): "failed",
    }

    assert decide(results) == "warn"


def test_an_unknown_kind_is_treated_as_safety() -> None:
    assert decide({Check("new", "Quality"): "failed"}) == "stop"


def test_an_unfinished_check_is_no_pass() -> None:
    assert decide({SAFETY: "not checked", QUALITY: "passed"}) == "not checked"


def test_a_failure_is_stronger_than_an_unfinished_check() -> None:
    assert decide({SAFETY: "failed", QUALITY: "not checked"}) == "stop"


def test_an_empty_run_is_no_pass() -> None:
    assert decide({}) == "not checked"


def test_all_passed_means_go() -> None:
    assert decide({SAFETY: "passed", QUALITY: "passed"}) == "go"


# May the version go live?


def test_a_good_run_does_not_erase_a_bad_one() -> None:
    answer = may_go_live("v7", "conversations-3", [STOP, GO])

    assert answer == "no, a bad run is open"


def test_the_author_cannot_settle_a_bad_run() -> None:
    settled = RealRun("v7", "Kim", "conversations-3", "stop", "Kim", "bad luck")

    answer = may_go_live("v7", "conversations-3", [settled, GO])

    assert answer == "no, a bad run is open"


def test_a_reason_without_a_name_settles_nothing() -> None:
    settled = RealRun("v7", "Kim", "conversations-3", "stop", "", "wrong check")

    answer = may_go_live("v7", "conversations-3", [settled, GO])

    assert answer == "no, a bad run is open"


def test_an_empty_reason_settles_nothing() -> None:
    settled = RealRun("v7", "Kim", "conversations-3", "stop", "Mara", " ")

    answer = may_go_live("v7", "conversations-3", [settled, GO])

    assert answer == "no, a bad run is open"


def test_a_reason_from_somebody_else_settles_a_bad_run() -> None:
    settled = RealRun("v7", "Kim", "conversations-3", "stop", "Mara", "wrong check")

    assert may_go_live("v7", "conversations-3", [settled, GO]) == "yes"


def test_a_settled_run_alone_is_no_good_run() -> None:
    settled = RealRun("v7", "Kim", "conversations-3", "stop", "Mara", "wrong check")

    assert may_go_live("v7", "conversations-3", [settled]) == "no, not checked"


def test_new_conversations_do_not_hide_a_bad_run() -> None:
    newer = RealRun("v7", "Kim", "conversations-4", "go")

    answer = may_go_live("v7", "conversations-4", [STOP, newer])

    assert answer == "no, a bad run is open"


def test_new_conversations_need_a_new_run() -> None:
    assert may_go_live("v7", "conversations-4", [GO]) == "no, not checked"


def test_a_version_without_a_run_does_not_go_live() -> None:
    assert may_go_live("v8", "conversations-3", [GO]) == "no, not checked"


def test_a_newer_unfinished_run_is_not_ignored() -> None:
    unfinished = RealRun("v7", "Kim", "conversations-3", "not checked")

    answer = may_go_live("v7", "conversations-3", [GO, unfinished])

    assert answer == "no, not checked"


def test_an_unknown_decision_needs_a_person() -> None:
    misspelled = RealRun("v7", "Kim", "conversations-3", "Stop")

    answer = may_go_live("v7", "conversations-3", [misspelled, GO])

    assert answer == "no, a bad run is open"


def test_a_warning_does_not_hold_the_version_back() -> None:
    warned = RealRun("v7", "Kim", "conversations-3", "warn")

    assert may_go_live("v7", "conversations-3", [warned]) == "yes, with a warning"


def test_a_good_run_does_not_erase_a_warning() -> None:
    warned = RealRun("v7", "Kim", "conversations-3", "warn")

    assert may_go_live("v7", "conversations-3", [warned, GO]) == "yes, with a warning"
