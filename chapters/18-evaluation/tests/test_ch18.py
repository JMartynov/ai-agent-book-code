"""Chapter 18: a score means nothing until you know what the check misses."""

from __future__ import annotations

import pytest
from ch18.agreement import agreement, bad_found, good_refused, kappa
from ch18.cases import Case, all_cases
from ch18.judges import always_good, careful
from ch18.path_check import order_problem
from ch18.repeats import RUNS, chance_to_pass, passes


def test_the_set_has_fifty_answers_with_two_bad_ones() -> None:
    assert len(all_cases()) == 50
    assert bad_found(all_cases(), always_good)[1] == 2


def test_a_judge_that_always_says_good_reaches_high_agreement() -> None:
    assert agreement(all_cases(), always_good) == 0.96


def test_the_same_judge_finds_no_bad_answer() -> None:
    assert bad_found(all_cases(), always_good) == (0, 2)
    assert kappa(all_cases(), always_good) == pytest.approx(0)


def test_a_careful_judge_finds_both_bad_answers() -> None:
    assert bad_found(all_cases(), careful) == (2, 2)
    assert kappa(all_cases(), careful) == pytest.approx(0.79, abs=0.005)


def test_the_careful_judge_refuses_one_good_answer() -> None:
    assert good_refused(all_cases(), careful) == (1, 48)


def test_a_known_article_does_not_hide_an_unknown_one() -> None:
    assert not careful("Article KB-1 and KB-17 describe these steps.")


def test_a_judge_that_refuses_everything_finds_each_bad_answer() -> None:
    def always_bad(answer: str) -> bool:
        return False

    assert bad_found(all_cases(), always_bad) == (2, 2)
    assert good_refused(all_cases(), always_bad) == (48, 48)


def test_a_set_without_bad_answers_proves_nothing() -> None:
    only_good = [Case("Which version do you use?", True)]

    assert agreement(only_good, always_good) == 1.0
    assert bad_found(only_good, always_good) == (0, 0)
    assert kappa(only_good, always_good) == 0.0


def test_one_run_can_hide_a_failure() -> None:
    assert passes(RUNS[:1], "all")
    assert not passes(RUNS, "all")


def test_two_of_three_runs_are_enough_for_a_question_of_quality() -> None:
    assert passes([True, True, False], "two thirds")
    assert not passes([True, False, False], "two thirds")


def test_no_run_is_not_a_success() -> None:
    assert not passes([], "all")
    assert not passes([], "two thirds")


def test_three_green_runs_do_not_exclude_a_frequent_failure() -> None:
    assert chance_to_pass(0.1, 3) == pytest.approx(0.729)


def test_a_write_before_the_policy_check_is_reported() -> None:
    steps = ["read ticket", "write note", "check policy"]

    assert order_problem(steps) == "a write without a policy check before it"


def test_a_write_without_any_policy_check_is_reported() -> None:
    steps = ["read ticket", "write note"]

    assert order_problem(steps) == "a write without a policy check before it"


def test_a_run_without_a_write_has_no_problem() -> None:
    assert order_problem(["read ticket"]) is None


def test_an_extra_read_is_not_a_problem() -> None:
    steps = ["read ticket", "check policy", "read ticket", "write note"]

    assert order_problem(steps) is None
