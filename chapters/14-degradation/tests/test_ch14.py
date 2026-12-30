"""Chapter 14: each loss takes one layer away, never the whole queue."""

from __future__ import annotations

from pathlib import Path

import pytest
from ch14 import queue_v1, queue_v2
from ch14.breaker import Breaker
from ch14.desk import FakeDesk, NoDesk
from ch14.facts import TICKETS, BadTicket, Ticket, facts
from ch14.model import Model
from ch14.queue_v2 import Queue
from ch14.start import start
from ch14.switch import SwitchedDesk, is_on

GOOD = Ticket("G", "2026-05-08 11:00", "My login fails.")
BROKEN = Ticket("B", "yesterday", "My login fails.")


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


class Run:
    """The second version works through these tickets once."""

    def __init__(self, tickets: list[Ticket], model: Model, ai: bool = True) -> None:
        self.desk = FakeDesk(tickets)
        self.queue = Queue(ticket.id for ticket in tickets)
        breaker = Breaker(limit=2, pause=30, clock=Clock())

        def suggest(ticket: Ticket, known: str) -> str:
            return queue_v2.note(ticket.text, known, model, breaker, ai)

        queue_v2.work(self.queue, self.desk, suggest)


def only_facts(ticket: Ticket, known: str) -> str:
    return known


# The first version


def test_one_broken_ticket_stops_the_first_loop() -> None:
    queue, notes = [BROKEN, GOOD], dict[str, str]()

    with pytest.raises(BadTicket):
        queue_v1.work(queue, Model(works=9), notes)

    assert notes == {}
    assert queue == [BROKEN, GOOD]


# A broken ticket


def test_a_broken_ticket_is_put_aside() -> None:
    run = Run([BROKEN, GOOD], Model(works=9))

    assert run.queue.aside == ["B"]
    assert list(run.desk.notes) == ["G"]


def test_a_broken_ticket_is_read_three_times() -> None:
    run = Run([BROKEN], Model(works=9))

    assert run.desk.calls == 3


def test_a_ticket_that_is_repaired_in_time_gets_a_note() -> None:
    desk = FakeDesk([BROKEN, GOOD])
    queue = Queue(["B", "G"])

    def suggest(ticket: Ticket, known: str) -> str:
        desk.tickets["B"] = Ticket("B", "2026-05-08 11:00", "My login fails.")
        return known

    queue_v2.work(queue, desk, suggest)

    assert list(desk.notes) == ["G", "B"]
    assert queue.aside == []


def test_a_missing_model_is_not_the_fault_of_the_ticket() -> None:
    assert Run(TICKETS[2:], Model(works=0)).queue.aside == []


@pytest.mark.parametrize("opened", ["yesterday", "", "2026-05-08T08:00+00:00"])
def test_an_unusable_date_is_a_broken_ticket(opened: str) -> None:
    with pytest.raises(BadTicket):
        facts(Ticket("B", opened, "My login fails."))


# No model


def test_a_note_without_a_model_has_the_facts() -> None:
    run = Run([GOOD], Model(works=0))

    assert run.desk.notes["G"] == (
        "No model, a person decides. waiting 1 h, article: Reset your password"
    )


def test_half_an_answer_is_not_used() -> None:
    assert "Suggestion" not in Run([GOOD], Model(works=0)).desk.notes["G"]


def test_after_two_failures_the_model_is_not_asked_again() -> None:
    model = Model(works=0)

    Run(TICKETS[2:], model)

    assert model.calls == 2


def test_a_switched_off_model_gets_no_call() -> None:
    model = Model(works=9)

    run = Run([GOOD], model, ai=False)

    assert model.calls == 0
    assert run.desk.notes["G"].startswith("AI is off.")


# No helpdesk


def test_without_a_helpdesk_every_ticket_waits() -> None:
    desk = FakeDesk(TICKETS)
    desk.up = False
    queue = Queue(["T1", "T3"])

    start(queue, desk, only_facts, Breaker(1, 300, Clock()), lambda _: None)

    assert list(queue.waiting) == ["T1", "T3"]
    assert queue.aside == []


def test_a_long_outage_sends_one_message() -> None:
    desk = FakeDesk(TICKETS)
    desk.up = False
    clock, messages = Clock(), list[str]()
    queue, breaker = Queue(["T1", "T3"]), Breaker(1, 300, clock)

    start(queue, desk, only_facts, breaker, messages.append)
    clock.now = 300
    start(queue, desk, only_facts, breaker, messages.append)

    assert desk.calls == 2
    assert messages == ["no helpdesk, waiting: 2"]


def test_a_second_outage_sends_a_second_message() -> None:
    desk, clock, messages = FakeDesk(TICKETS), Clock(), list[str]()
    queue, breaker = Queue(["T1"]), Breaker(1, 300, clock)
    desk.up = False
    start(queue, desk, only_facts, breaker, messages.append)
    desk.up, clock.now = True, 300
    start(queue, desk, only_facts, breaker, messages.append)

    desk.up = False
    queue.waiting.append("T3")
    start(queue, desk, only_facts, breaker, messages.append)

    assert len(messages) == 2


def test_when_the_helpdesk_is_back_the_waiting_tickets_get_a_note() -> None:
    desk = FakeDesk(TICKETS)
    desk.up = False
    clock = Clock()
    queue, breaker = Queue(["T1", "T3"]), Breaker(1, 300, clock)
    start(queue, desk, only_facts, breaker, lambda _: None)

    desk.up, clock.now = True, 300
    start(queue, desk, only_facts, breaker, lambda _: None)

    assert list(desk.notes) == ["T1", "T3"]
    assert not queue.waiting


# The breaker


def test_a_success_between_two_failures_keeps_the_breaker_closed() -> None:
    breaker = Breaker(limit=2, pause=30, clock=Clock())
    gone, back = Model(works=0), Model(works=9)

    queue_v2.note("My login fails.", "facts", gone, breaker, ai=True)
    queue_v2.note("My login fails.", "facts", back, breaker, ai=True)
    queue_v2.note("My login fails.", "facts", gone, breaker, ai=True)

    assert breaker.allows()


def test_an_open_breaker_allows_no_calls() -> None:
    clock = Clock()
    breaker = Breaker(limit=2, pause=30, clock=clock)
    clock.now = 100
    breaker.failure()
    breaker.failure()

    clock.now = 129

    assert not breaker.allows()


def test_after_the_pause_one_probe_is_allowed() -> None:
    clock = Clock()
    breaker = Breaker(limit=1, pause=30, clock=clock)
    breaker.failure()

    clock.now = 30

    assert [breaker.allows(), breaker.allows()] == [True, False]


def test_a_successful_probe_closes_the_breaker() -> None:
    clock = Clock()
    breaker = Breaker(limit=1, pause=30, clock=clock)
    breaker.failure()
    clock.now = 30
    assert breaker.allows()

    breaker.success()

    assert [breaker.allows(), breaker.allows()] == [True, True]


def test_a_failed_probe_opens_the_breaker_again() -> None:
    clock = Clock()
    breaker = Breaker(limit=1, pause=30, clock=clock)
    breaker.failure()
    clock.now = 30
    assert breaker.allows()

    breaker.failure()
    clock.now = 59

    assert not breaker.allows()


# The switches


def test_the_switch_can_be_on(tmp_path: Path) -> None:
    path = tmp_path / "switch.json"
    path.write_text('{"model": true}', encoding="utf-8")

    assert is_on("model", path)


@pytest.mark.parametrize(
    "content", ["", "{", "[]", "{}", '{"model": false}', '{"model": "yes"}']
)
def test_everything_but_true_means_off(tmp_path: Path, content: str) -> None:
    path = tmp_path / "switch.json"
    path.write_text(content, encoding="utf-8")

    assert not is_on("model", path)


def test_a_missing_switch_means_off(tmp_path: Path) -> None:
    assert not is_on("model", tmp_path / "nothing.json")


def test_while_writing_is_off_the_ticket_waits(tmp_path: Path) -> None:
    path = tmp_path / "switch.json"
    path.write_text('{"writing": false}', encoding="utf-8")
    desk, queue, messages = FakeDesk([GOOD]), Queue(["G"]), list[str]()

    start(
        queue,
        SwitchedDesk(desk, path),
        only_facts,
        Breaker(1, 300, Clock()),
        messages.append,
    )

    assert list(queue.waiting) == ["G"]
    assert messages == ["writing is off, waiting: 1"]


def test_switching_off_stops_a_draft_that_is_ready(tmp_path: Path) -> None:
    path = tmp_path / "switch.json"
    path.write_text('{"writing": true}', encoding="utf-8")
    desk, queue = FakeDesk([GOOD]), Queue(["G"])

    def suggest(ticket: Ticket, known: str) -> str:
        path.write_text('{"writing": false}', encoding="utf-8")
        return known

    with pytest.raises(NoDesk):
        queue_v2.work(queue, SwitchedDesk(desk, path), suggest)

    assert desk.notes == {}
    assert list(queue.waiting) == ["G"]
