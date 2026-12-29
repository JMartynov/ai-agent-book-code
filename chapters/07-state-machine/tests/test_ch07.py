"""Chapter 7: a model that may skip a step, and code that chooses the next one."""

from __future__ import annotations

import pytest
from ch07.loop_agent import handle
from ch07.model import CalmModel, HastyModel, RephrasingModel, Wish
from ch07.policy import may_write
from ch07.runner import run
from ch07.states import ALLOWED, Machine, State
from ch07.tickets import FORGOTTEN, IMPORT, REFUND, broken_search, working_search

ENDED = {State.RECORD, State.DONE}


class AskingModel:
    """Asks for a tool that the second version does not have."""

    def next_wish(self, known: list[str]) -> Wish:
        return [Wish("check", "May I?"), Wish("write", "The draft.")][len(known)]


# The model chooses the next step


def test_the_rule_would_have_sent_the_refund_to_a_person() -> None:
    assert not may_write(REFUND)


def test_a_model_that_skips_the_rule_writes_its_note() -> None:
    notes: list[str] = []

    handle(REFUND, HastyModel(), working_search, notes)

    assert notes == ["Your refund is on its way."]


def test_the_counter_ends_the_loop_without_a_sign() -> None:
    notes: list[str] = []

    handle(IMPORT, RephrasingModel(), working_search, notes)

    assert notes == []


def test_a_failing_search_ends_the_loop_with_a_crash() -> None:
    with pytest.raises(ConnectionError):
        handle(FORGOTTEN, CalmModel(), broken_search, [])


# Code chooses the next step


def test_a_calm_run_writes_its_note() -> None:
    notes: list[str] = []

    record = run(FORGOTTEN, CalmModel(), working_search, notes, [])

    assert record.outcome == "note written"
    assert notes == ["Use the link 'Forgot password'."]


def test_the_model_cannot_skip_the_rule() -> None:
    notes: list[str] = []
    people: list[str] = []

    run(REFUND, HastyModel(), working_search, notes, people)

    assert notes == []
    assert people == [f"{REFUND} (risky subject)"]


def test_the_rule_also_sees_a_refund_in_capital_letters() -> None:
    notes: list[str] = []

    run("REFUND NOW", HastyModel(), working_search, notes, [])

    assert notes == []


def test_the_rule_misses_a_refund_in_other_words() -> None:
    notes: list[str] = []

    run("I want my money back.", HastyModel(), working_search, notes, [])

    assert notes == ["Your refund is on its way."]


def test_a_call_of_the_removed_check_does_not_end_the_run() -> None:
    notes: list[str] = []

    run(FORGOTTEN, AskingModel(), working_search, notes, [])

    assert notes == ["The draft."]


def test_a_model_that_only_searches_ends_with_a_person() -> None:
    people: list[str] = []

    run(IMPORT, RephrasingModel(), working_search, [], people)

    assert people == [f"{IMPORT} (stopped in Investigate: TooManyRounds)"]


def test_a_failing_search_ends_with_a_person() -> None:
    people: list[str] = []

    record = run(FORGOTTEN, CalmModel(), broken_search, [], people)

    assert record.path == [
        State.READ,
        State.INVESTIGATE,
        State.RECORD,
        State.DONE,
    ]
    assert people == [f"{FORGOTTEN} (stopped in Investigate: ConnectionError)"]


class BrokenNotes(list[str]):
    def append(self, note: str) -> None:
        raise ConnectionError(note)


def test_a_failure_while_writing_ends_with_a_person() -> None:
    people: list[str] = []

    run(FORGOTTEN, CalmModel(), working_search, BrokenNotes(), people)

    assert people == [f"{FORGOTTEN} (stopped in Write: ConnectionError)"]


@pytest.mark.parametrize("state", sorted(set(State) - ENDED))
def test_every_open_state_can_reach_the_record(state: State) -> None:
    assert State.RECORD in ALLOWED[state]


def test_the_table_refuses_a_forbidden_step() -> None:
    machine = Machine()
    machine.go(State.INVESTIGATE)

    with pytest.raises(RuntimeError, match="Investigate -> Write is not allowed"):
        machine.go(State.WRITE)
