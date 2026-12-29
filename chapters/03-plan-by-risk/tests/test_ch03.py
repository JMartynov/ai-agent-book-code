"""Chapter 3: the order of the work decides when the bad news arrives."""

from __future__ import annotations

import pytest
from ch03 import after, before, by_risk, by_size
from ch03.bad_news import answered_on
from ch03.checks import HELPDESKS, look_at
from ch03.gate import Evidence, Limits, decide
from ch03.tasks import NOTES, TASKS, USERS, Task, without_need

FIRST = Task("A", "Needed by B", 2)
QUESTION = Task("B", "Answers a question", 1, ("A",), "Does it work?")


def total_days(plan: list[Task]) -> int:
    return sum(t.days for t in plan)


def started_too_early(plan: list[Task]) -> list[str]:
    seen: set[str] = set()
    early = []
    for task in plan:
        early += [task.id] * (not seen.issuperset(task.needs))
        seen.add(task.id)
    return early


# The two orders


def test_the_easy_tasks_first_leave_eight_days_after_the_no(
    capsys: pytest.CaptureFixture[str],
) -> None:
    before.main()

    assert capsys.readouterr().out.endswith("NO\n8 of 24 days are left.\n")


def test_risk_first_leaves_seventeen_days_after_the_no(
    capsys: pytest.CaptureFixture[str],
) -> None:
    after.main()

    assert capsys.readouterr().out.endswith("NO\n17 of 24 days are left.\n")


def test_risk_first_starts_with_the_path_to_the_note() -> None:
    project, _, reading, note, *_ = TASKS

    assert by_risk.order(TASKS)[:3] == [project, reading, note]


def test_the_trial_needs_twenty_days_with_everything_before_it() -> None:
    path = by_risk.path_to(TASKS[9], TASKS, done=[])

    assert total_days(path) == 20


def test_smallest_first_learns_late_whether_notes_are_possible() -> None:
    assert answered_on(by_size.order(TASKS))[NOTES] == 16


def test_the_smallest_task_that_can_start_comes_first() -> None:
    t01, t02, t03, t04, t05, t06, t07, t08, t09, t10 = TASKS

    expected = [t01, t02, t03, t07, t08, t09, t05, t04, t06, t10]
    assert by_size.order(TASKS) == expected


def test_the_whole_path_decides() -> None:
    long_path = Task("C", "Small, but needs D", 1, ("D",), "Expensive?")
    needed = Task("D", "Needed by C", 9)
    short_path = Task("E", "Needs nothing", 3, (), "Cheap?")

    plan = by_risk.order([long_path, needed, short_path])

    assert plan == [short_path, needed, long_path]


def test_risk_first_answers_the_questions_on_days_7_then_20() -> None:
    assert answered_on(by_risk.order(TASKS)) == {NOTES: 7, USERS: 20}


def test_both_orders_take_the_same_time() -> None:
    assert total_days(by_size.order(TASKS)) == total_days(by_risk.order(TASKS))


def test_both_orders_contain_the_same_tasks() -> None:
    assert set(by_size.order(TASKS)) == set(by_risk.order(TASKS))


@pytest.mark.parametrize("order", [by_size.order, by_risk.order])
def test_no_ticket_starts_before_what_it_needs(order) -> None:  # type: ignore[no-untyped-def]
    assert started_too_early(order(TASKS)) == []


def test_what_a_question_needs_comes_with_it() -> None:
    assert by_risk.path_to(QUESTION, [QUESTION, FIRST], done=[]) == [FIRST, QUESTION]


def test_finished_work_is_not_planned_twice() -> None:
    assert by_risk.path_to(QUESTION, [QUESTION, FIRST], done=[FIRST]) == [QUESTION]


def test_a_trial_without_the_first_helpdesk_ends_on_day_15() -> None:
    shorter = without_need(TASKS, "T10", "T06")

    assert answered_on(by_risk.order(shorter))[USERS] == 15


# The gate


def test_a_gate_without_evidence_does_not_open() -> None:
    assert decide(Evidence(None, None, None), Limits()) == "NOT ENOUGH EVIDENCE"


@pytest.mark.parametrize(
    "evidence",
    [Evidence(None, 15, True), Evidence(3, None, True), Evidence(3, 15, None)],
)
def test_one_missing_answer_keeps_the_gate_closed(evidence: Evidence) -> None:
    assert decide(evidence, Limits()) == "NOT ENOUGH EVIDENCE"


def test_good_evidence_opens_the_gate() -> None:
    assert decide(look_at(HELPDESKS[0]), Limits()) == "GO"


def test_poor_search_results_change_the_plan() -> None:
    assert decide(look_at(HELPDESKS[1]), Limits()).startswith("PIVOT: repair")


def test_a_helpdesk_without_internal_notes_stops_the_plan() -> None:
    assert decide(look_at(HELPDESKS[2]), Limits()) == "STOP"


@pytest.mark.parametrize(
    ("rule", "found", "decision"),
    [
        (3, 11, "PIVOT: repair the articles first"),
        (3, 12, "GO"),
        (14, 18, "GO"),
        (15, 18, "PIVOT: write the rule, not the agent"),
        (15, 11, "PIVOT: write the rule, not the agent"),
    ],
)
def test_the_limits_are_exact(rule: int, found: int, decision: str) -> None:
    assert decide(Evidence(rule, found, True), Limits()) == decision


def test_a_known_no_stops_the_plan_before_the_other_answers() -> None:
    assert decide(Evidence(None, None, False), Limits()) == "STOP"


def test_without_internal_notes_a_good_rule_does_not_help() -> None:
    assert decide(Evidence(18, 18, False), Limits()) == "STOP"


def test_a_rule_that_answers_most_questions_replaces_the_agent() -> None:
    assert decide(Evidence(16, 18, True), Limits()).startswith("PIVOT: write the rule")
