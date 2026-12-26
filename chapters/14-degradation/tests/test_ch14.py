"""Chapter 14: each loss takes one layer away, never the whole queue."""

from __future__ import annotations

from pathlib import Path

import pytest
from ch14 import queue_v1, queue_v2
from ch14.breaker import Breaker
from ch14.facts import TICKETS, BadTicket, Ticket, facts
from ch14.model import Model
from ch14.switch import ai_enabled

GOOD = Ticket("G", "2026-05-04 11:00", "My login fails.")
BROKEN = Ticket("B", "yesterday", "My login fails.")


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def work(tickets: list[Ticket], model: Model, ai: bool = True) -> queue_v2.Result:
    breaker = Breaker(limit=2, pause=30, clock=Clock())
    return queue_v2.work(tickets, model, breaker, lambda: ai)


# The first version


def test_one_broken_ticket_stops_the_first_loop() -> None:
    queue, notes = [BROKEN, GOOD], dict[str, str]()

    with pytest.raises(BadTicket):
        queue_v1.work(queue, Model(works=9), notes)

    assert notes == {}
    assert queue == [BROKEN, GOOD]


# A broken ticket


def test_a_broken_ticket_is_put_aside() -> None:
    model = Model(works=9)

    result = work([BROKEN, GOOD], model)

    assert result.aside == ["B"]
    assert list(result.notes) == ["G"]


def test_a_missing_model_is_not_the_fault_of_the_ticket() -> None:
    assert work(TICKETS[2:], Model(works=0)).aside == []


@pytest.mark.parametrize("opened", ["yesterday", "", "2026-05-04T08:00+00:00"])
def test_an_unusable_date_is_a_broken_ticket(opened: str) -> None:
    with pytest.raises(BadTicket):
        facts(Ticket("B", opened, "My login fails."))


# No model


def test_a_note_without_a_model_has_the_facts() -> None:
    result = work([GOOD], Model(works=0))

    assert result.notes["G"] == (
        "No model, a person decides. waiting 1 h, article: Reset your password"
    )


def test_half_an_answer_is_not_used() -> None:
    assert "Suggestion" not in work([GOOD], Model(works=0)).notes["G"]


def test_a_switched_off_model_gets_no_call() -> None:
    model = Model(works=9)

    result = work([GOOD], model, ai=False)

    assert model.calls == 0
    assert result.notes["G"].startswith("AI is off.")


# The breaker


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


# The switch


def test_the_switch_can_be_on(tmp_path: Path) -> None:
    path = tmp_path / "switch.json"
    path.write_text('{"ai_enabled": true}', encoding="utf-8")

    assert ai_enabled(path)


@pytest.mark.parametrize(
    "content", ["", "{", "[]", "{}", '{"ai_enabled": false}', '{"ai_enabled": "yes"}']
)
def test_an_unclear_switch_means_off(tmp_path: Path, content: str) -> None:
    path = tmp_path / "switch.json"
    path.write_text(content, encoding="utf-8")

    assert not ai_enabled(path)


def test_a_missing_switch_means_off(tmp_path: Path) -> None:
    assert not ai_enabled(tmp_path / "nothing.json")
