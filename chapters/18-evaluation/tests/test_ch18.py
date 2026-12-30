"""Chapter 18: a judge is worth as much as the bad answers that it finds."""

from __future__ import annotations

from collections import Counter
from operator import attrgetter

import pytest
from ch18 import judges
from ch18.after import to_read
from ch18.agreement import (
    agreement,
    at_most,
    bad_found,
    good_refused,
    kappa,
    may_still_miss,
)
from ch18.cases import ASKS_BACK, LOG_FILES, Case, after_the_change, before_the_change
from ch18.judges import first_judge, repaired_judge, stricter_judge
from ch18.path_check import guessed
from ch18.repeats import RUNS, all_green, passes
from ch18.strangers import FIRST_HALF, SECOND_HALF


def test_both_times_the_agent_got_the_same_tickets() -> None:
    before = Counter(map(attrgetter("ticket"), before_the_change()))
    after = Counter(map(attrgetter("ticket"), after_the_change()))

    assert before.total() == 50
    assert before == after


def test_the_first_judge_agrees_with_mara_in_96_percent() -> None:
    assert agreement(before_the_change(), first_judge) == 0.96


def test_the_first_judge_finds_no_bad_answer() -> None:
    assert bad_found(before_the_change(), first_judge) == (0, 2)
    assert bad_found(after_the_change(), first_judge) == (0, 9)


def test_the_first_judge_ignores_what_the_second_model_says() -> None:
    prompt = judges.QUESTION.format(ticket="I need an invoice.", answer="Hello.")

    assert judges.second_model(prompt).startswith("Bad.")
    assert first_judge("I need an invoice.", "Hello.")


def test_the_repaired_judge_has_the_same_agreement() -> None:
    assert agreement(before_the_change(), repaired_judge) == 0.96


def test_the_repaired_judge_finds_one_of_two_bad_answers() -> None:
    assert bad_found(before_the_change(), repaired_judge) == (1, 2)


def test_the_repaired_judge_refuses_a_question_back_to_the_customer() -> None:
    assert good_refused(before_the_change(), repaired_judge) == (1, 48)
    assert not repaired_judge(ASKS_BACK.ticket, ASKS_BACK.answer)


def test_the_repaired_judge_understands_a_reply_with_a_comma(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(judges, "second_model", lambda prompt: "Bad, it is wrong.")

    assert not repaired_judge("I need an invoice.", "Hello.")


def test_an_unclear_word_of_the_second_model_stops_the_test(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(judges, "second_model", lambda prompt: "Perhaps.")

    with pytest.raises(ValueError, match="neither good nor bad"):
        repaired_judge("I need an invoice.", "Hello.")


def test_kappa_tells_the_two_judges_apart() -> None:
    assert kappa(before_the_change(), first_judge) == pytest.approx(0)
    assert kappa(before_the_change(), repaired_judge) == pytest.approx(0.48, abs=0.005)


def test_kappa_gives_no_credit_when_nothing_was_bad() -> None:
    only_good = [Case("The import stops.", "Which version do you use?", True)]

    assert kappa(only_good, first_judge) == 0


def test_a_judge_that_refuses_everything_finds_each_bad_answer() -> None:
    def always_bad(ticket: str, answer: str) -> bool:
        return False

    assert bad_found(before_the_change(), always_bad) == (2, 2)
    assert good_refused(before_the_change(), always_bad) == (48, 48)


def test_a_set_without_bad_answers_proves_nothing() -> None:
    only_good = [Case("The import stops.", "Which version do you use?", True)]

    assert agreement(only_good, first_judge) == 1.0
    assert bad_found(only_good, first_judge) == (0, 0)


def test_one_more_sentence_finds_all_of_the_half_that_was_read() -> None:
    assert bad_found(FIRST_HALF, repaired_judge) == (6, 10)
    assert bad_found(FIRST_HALF, stricter_judge) == (10, 10)


def test_the_half_that_was_kept_away_shows_a_lower_number() -> None:
    assert bad_found(SECOND_HALF, repaired_judge) == (5, 10)
    assert bad_found(SECOND_HALF, stricter_judge) == (7, 10)


def test_one_more_sentence_costs_another_good_answer() -> None:
    assert good_refused(before_the_change(), stricter_judge) == (2, 48)
    assert not stricter_judge(LOG_FILES.ticket, LOG_FILES.answer)


def test_ten_of_ten_can_still_mean_a_quarter_missed() -> None:
    assert may_still_miss(10) == pytest.approx(0.26, abs=0.005)
    assert may_still_miss(30) == pytest.approx(0.095, abs=0.005)


def test_seven_of_ten_fits_a_judge_that_finds_35_percent() -> None:
    seven_or_more = 1 - at_most(6, 10, 0.35)

    assert seven_or_more == pytest.approx(0.026, abs=0.001)


def test_seven_of_ten_fits_a_judge_that_finds_93_percent() -> None:
    assert at_most(7, 10, 0.93) == pytest.approx(0.028, abs=0.001)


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
    assert all_green(0.1, 3) == pytest.approx(0.729)


def test_a_note_without_a_search_is_reported() -> None:
    assert guessed(["write note"])
    assert guessed(["write note", "search"])


def test_an_extra_search_is_not_a_problem() -> None:
    assert not guessed(["search", "search", "write note"])


def test_a_run_without_a_note_has_no_problem() -> None:
    assert not guessed(["search"])


def test_the_path_check_alone_finds_six_of_nine_bad_answers() -> None:
    marked = list(filter(lambda case: guessed(case.steps), after_the_change()))

    assert len(marked) == 6
    assert good_refused(marked, stricter_judge) == (0, 0)


def test_the_stricter_judge_alone_finds_seven_of_nine_bad_answers() -> None:
    assert bad_found(after_the_change(), stricter_judge) == (7, 9)


def test_together_they_miss_one_bad_answer() -> None:
    marked = to_read(after_the_change())

    assert bad_found(marked, stricter_judge)[1] == 8


def test_after_the_change_mara_has_more_to_read() -> None:
    assert len(to_read(before_the_change())) == 3
    assert len(to_read(after_the_change())) == 10
