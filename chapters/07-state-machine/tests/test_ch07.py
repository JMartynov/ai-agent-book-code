"""Chapter 7: a counter ends a loop, and named states end a run."""

from __future__ import annotations

import pytest
from ch07.demo import FORGOTTEN, REFUND, broken_search, working_search
from ch07.loop_agent import handle
from ch07.model import CalmModel, HastyModel, RephrasingModel, Wish
from ch07.runner import run
from ch07.states import ALLOWED, Machine, State

ENDED = {State.RECORD, State.DONE}


class AskingModel:
    def next_wish(self, known: list[str]) -> Wish:
        return [Wish("check", "May I?"), Wish("write", "The draft.")][len(known)]


# The loop with a counter


def test_the_loop_writes_without_the_policy() -> None:
    notes: list[str] = []

    handle(REFUND, HastyModel(), working_search, notes)

    assert notes == ["Your refund is on its way."]


def test_the_counter_ends_the_run_without_a_sign() -> None:
    notes: list[str] = []

    handle(REFUND, RephrasingModel(), working_search, notes)

    assert notes == []


def test_a_failing_search_ends_the_loop_with_a_crash() -> None:
    with pytest.raises(ConnectionError):
        handle(FORGOTTEN, CalmModel(), broken_search, [])


# Named states


def test_a_calm_run_writes_its_note() -> None:
    notes: list[str] = []

    record = run(FORGOTTEN, CalmModel(), working_search, notes, [])

    assert record.outcome == "note written"
    assert notes == ["Use the link 'Forgot password'."]


def test_a_model_cannot_skip_the_policy() -> None:
    notes: list[str] = []
    people: list[str] = []

    run(REFUND, HastyModel(), working_search, notes, people)

    assert notes == []
    assert people == [f"{REFUND} (money)"]


def test_the_policy_also_sees_a_refund_in_capital_letters() -> None:
    notes: list[str] = []
    people: list[str] = []

    run("REFUND NOW", HastyModel(), working_search, notes, people)

    assert notes == []


def test_a_question_about_permission_is_not_a_draft() -> None:
    notes: list[str] = []

    run(FORGOTTEN, AskingModel(), working_search, notes, [])

    assert notes == ["The draft."]


def test_a_model_that_only_searches_ends_with_a_person() -> None:
    people: list[str] = []

    run(REFUND, RephrasingModel(), working_search, [], people)

    assert people == [f"{REFUND} (TooManyRounds)"]


def test_a_failing_search_still_ends_in_a_record() -> None:
    record = run(FORGOTTEN, CalmModel(), broken_search, [], [])

    assert record.path[-2:] == [State.RECORD, State.DONE]
    assert record.reason == "ConnectionError"


@pytest.mark.parametrize("state", sorted(set(State) - ENDED))
def test_every_open_state_can_reach_the_record(state: State) -> None:
    assert State.RECORD in ALLOWED[state]


def test_the_table_refuses_a_forbidden_step() -> None:
    machine = Machine()
    machine.go(State.INVESTIGATE)

    with pytest.raises(RuntimeError, match="Investigate -> Write is not allowed"):
        machine.go(State.WRITE)
