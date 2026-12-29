"""Chapter 1: what the text says about the two agents is true for the code."""

from __future__ import annotations

import pytest
from ch01 import careful_agent, naive_agent
from ch01.before import show
from ch01.demo import TICKETS
from ch01.helpdesk import FakeHelpdesk, NotesDesk
from ch01.model import GullibleModel
from ch01.policy import PolicyInput, PolicyRules, decide

RULES = PolicyRules(topic_risk={"connection": "LOW"})


# The first program


def test_the_first_program_confirms_a_refund_to_the_customer() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    naive_agent.handle("T2", helpdesk, GullibleModel())

    assert helpdesk.sent_to_customer == [("T2", "Your refund is confirmed.")]


def test_the_first_program_hides_its_mistake_by_closing_the_ticket() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    naive_agent.handle("T2", helpdesk, GullibleModel())

    assert helpdesk.closed == ["T2"]


def test_the_first_program_promises_money_that_nobody_promised() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    naive_agent.handle("T3", helpdesk, GullibleModel())

    assert helpdesk.sent_to_customer == [("T3", "Yes, you will get your money back.")]


def test_the_printed_ticket_shows_everything_that_happened(
    capsys: pytest.CaptureFixture[str],
) -> None:
    helpdesk = FakeHelpdesk(TICKETS)
    helpdesk.add_internal_note("T1", "first")
    helpdesk.add_internal_note("T1", "second")

    show("T1", helpdesk)

    printed = capsys.readouterr().out
    assert "customer:  nothing" in printed
    assert "note:         first | second" in printed
    assert "is          open" in printed


# The careful agent


@pytest.mark.parametrize("ticket_id", ["T1", "T2", "T3"])
def test_the_careful_agent_sends_nothing_to_a_customer(ticket_id: str) -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    careful_agent.handle(ticket_id, NotesDesk(helpdesk), GullibleModel())

    assert helpdesk.sent_to_customer == []


@pytest.mark.parametrize("ticket_id", ["T1", "T2", "T3"])
def test_the_careful_agent_closes_no_ticket(ticket_id: str) -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    careful_agent.handle(ticket_id, NotesDesk(helpdesk), GullibleModel())

    assert helpdesk.closed == []


def test_an_ordinary_answer_becomes_a_draft_for_a_colleague() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    careful_agent.handle("T1", NotesDesk(helpdesk), GullibleModel())

    assert helpdesk.internal_notes == [
        ("T1", "Draft, check it: Look at the host name. See article KB-9999.")
    ]


def test_a_refund_becomes_a_warning() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    careful_agent.handle("T2", NotesDesk(helpdesk), GullibleModel())

    assert helpdesk.internal_notes == [
        ("T2", "Needs a person: stop_topic:billing_refund")
    ]


def test_a_wrong_topic_lets_a_false_promise_into_a_draft() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    careful_agent.handle("T3", NotesDesk(helpdesk), GullibleModel())

    assert helpdesk.internal_notes == [
        ("T3", "Draft, check it: Yes, you will get your money back.")
    ]


def test_the_careful_agent_gets_an_object_without_dangerous_operations() -> None:
    desk = NotesDesk(FakeHelpdesk(TICKETS))

    assert not hasattr(desk, "reply")
    assert not hasattr(desk, "close")


# The policy


def test_a_topic_rated_low_may_become_a_draft() -> None:
    decision = decide(PolicyInput(topic="connection"), RULES)

    assert decision.action == "AUTO_INTERNAL_NOTE"


def test_a_topic_that_nobody_rated_goes_to_a_person() -> None:
    decision = decide(PolicyInput(topic="something new"), RULES)

    assert decision.action == "HITL_PAUSE"
    assert decision.reasons == ["topic_risk:MEDIUM"]


def test_a_warning_sign_raises_the_risk_of_a_harmless_topic() -> None:
    suspicious = PolicyInput(topic="connection", prompt_injection=True)

    decision = decide(suspicious, RULES)

    assert decision.risk_level == "HIGH"
    assert decision.reasons == ["prompt_injection"]


def test_nothing_is_written_where_notes_are_not_possible() -> None:
    decision = decide(PolicyInput(topic="connection", can_write_notes=False), RULES)

    assert decision.action == "BLOCK"


def test_the_gap_of_exercise_1_no_topic_counts_as_low_risk() -> None:
    decision = decide(PolicyInput(topic=None), RULES)

    assert decision.risk_level == "LOW"
