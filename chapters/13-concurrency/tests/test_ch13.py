"""Chapter 13: an answer is valid only for the ticket that was read."""

from __future__ import annotations

from ch13 import run_v1, run_v2
from ch13.desk import AGENT, Message, Ticket, TicketWithClock
from ch13.echo import only_own_note
from ch13.loop import never
from ch13.watch import LIMIT, watch

QUESTION = Message("customer", "I cannot connect.")
SOLVED = Message("colleague", "This is solved, it was the firewall.")


def notes(ticket: Ticket) -> list[str]:
    return [m.text for m in ticket.messages if m.author == AGENT]


# The first version


def test_the_first_version_answers_an_old_ticket() -> None:
    ticket = Ticket([QUESTION], {"think": SOLVED})

    run_v1.answer(ticket)

    assert ticket.messages[-2:] == [
        SOLVED,
        Message(AGENT, "Please send us the log file."),
    ]


def test_without_the_echo_rule_the_agent_answers_itself_until_the_limit() -> None:
    ticket = Ticket([QUESTION])

    watch(ticket, run_v2.answer, never)

    assert len(notes(ticket)) == LIMIT


# Compare the version


def test_an_unchanged_ticket_gets_one_note() -> None:
    ticket = Ticket([QUESTION])

    assert run_v2.answer(ticket) == "done"
    assert len(notes(ticket)) == 1


def test_a_changed_ticket_gets_no_note() -> None:
    ticket = Ticket([QUESTION], {"think": SOLVED})

    assert run_v2.answer(ticket) == "stale"
    assert notes(ticket) == []


def test_a_new_run_sees_the_message_of_the_colleague() -> None:
    ticket = Ticket([QUESTION], {"think": SOLVED})

    run_v2.answer(ticket)
    run_v2.answer(ticket)

    assert notes(ticket) == ["Nothing to do, the problem is solved."]


# The echo


def test_our_own_note_starts_no_run() -> None:
    ticket = Ticket([QUESTION])

    assert watch(ticket, run_v2.answer, only_own_note) == ["done", "ignored"]


def test_a_customer_message_after_our_note_starts_a_run() -> None:
    ticket = Ticket([QUESTION])
    run_v2.answer(ticket)

    ticket.add(Message("customer", "It still fails."))

    assert not only_own_note(ticket)


def test_a_note_that_missed_a_message_is_no_echo() -> None:
    ticket = Ticket([QUESTION], {"gap": SOLVED})

    run_v2.answer(ticket)

    assert not only_own_note(ticket)


def test_a_message_in_the_gap_gets_a_second_note() -> None:
    ticket = Ticket([QUESTION], {"gap": SOLVED})

    assert watch(ticket, run_v2.answer, only_own_note) == ["done", "done", "ignored"]
    assert notes(ticket)[-1] == "Nothing to do, the problem is solved."


# The limits


def test_a_change_after_the_check_is_not_noticed() -> None:
    ticket = Ticket([QUESTION], {"gap": SOLVED})

    assert run_v2.answer(ticket) == "done"
    assert notes(ticket) == ["Please send us the log file."]


def test_a_version_in_whole_seconds_misses_a_second_change() -> None:
    ticket = TicketWithClock([QUESTION], {"think": SOLVED})

    assert run_v2.answer(ticket) == "done"
