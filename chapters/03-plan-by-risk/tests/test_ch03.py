"""Chapter 3: the order of the work decides when the bad news arrives."""

from __future__ import annotations

import pytest
from ch03 import by_risk, by_size
from ch03.bad_news import answered_on
from ch03.checks import HELPDESKS, look_at
from ch03.gate import Evidence, Limits, decide
from ch03.tickets import NOTES, TICKETS, USERS, Ticket, without_need

FIRST = Ticket("A", "Needed by B", 2)
QUESTION = Ticket("B", "Answers a question", 1, ("A",), "Does it work?")


def total_days(plan: list[Ticket]) -> int:
    return sum(t.days for t in plan)


def started_too_early(plan: list[Ticket]) -> list[str]:
    seen: set[str] = set()
    early = []
    for ticket in plan:
        early += [ticket.id] * (not seen.issuperset(ticket.needs))
        seen.add(ticket.id)
    return early


# The two orders


def test_smallest_first_learns_late_whether_notes_are_possible() -> None:
    assert answered_on(by_size.order(TICKETS))[NOTES] == 16


def test_risk_first_answers_the_cheapest_stopping_question_first() -> None:
    assert answered_on(by_risk.order(TICKETS)) == {NOTES: 7, USERS: 20}


def test_both_orders_take_the_same_time() -> None:
    assert total_days(by_size.order(TICKETS)) == total_days(by_risk.order(TICKETS))


def test_both_orders_contain_the_same_tickets() -> None:
    assert set(by_size.order(TICKETS)) == set(by_risk.order(TICKETS))


@pytest.mark.parametrize("order", [by_size.order, by_risk.order])
def test_no_ticket_starts_before_what_it_needs(order) -> None:  # type: ignore[no-untyped-def]
    assert started_too_early(order(TICKETS)) == []


def test_what_a_question_needs_comes_with_it() -> None:
    assert by_risk.path_to(QUESTION, [QUESTION, FIRST], done=[]) == [FIRST, QUESTION]


def test_finished_work_is_not_planned_twice() -> None:
    assert by_risk.path_to(QUESTION, [QUESTION, FIRST], done=[FIRST]) == [QUESTION]


def test_removing_a_false_dependency_brings_the_answer_forward() -> None:
    shorter = without_need(TICKETS, "T10", "T06")

    assert answered_on(by_risk.order(shorter))[USERS] == 15


# The gate


def test_a_gate_without_evidence_does_not_open() -> None:
    assert decide(Evidence(None, None, None), Limits()) == "NOT ENOUGH EVIDENCE"


def test_one_missing_answer_keeps_the_gate_closed() -> None:
    assert decide(Evidence(3, 15, None), Limits()) == "NOT ENOUGH EVIDENCE"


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
    ],
)
def test_the_limits_are_exact(rule: int, found: int, decision: str) -> None:
    assert decide(Evidence(rule, found, True), Limits()) == decision


def test_a_known_no_stops_the_plan_before_the_other_answers() -> None:
    assert decide(Evidence(None, None, False), Limits()) == "STOP"


def test_a_rule_that_answers_most_questions_replaces_the_agent() -> None:
    assert decide(Evidence(16, 18, True), Limits()).startswith("PIVOT: write the rule")
