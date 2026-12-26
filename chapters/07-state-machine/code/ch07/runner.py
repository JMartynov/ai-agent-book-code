"""The second version: code chooses the next state, and every run ends in a record."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from ch07.model import Model
from ch07.policy import may_write
from ch07.states import Machine, State

ROUNDS = 3


@dataclass(frozen=True)
class RunRecord:
    path: list[State]
    outcome: str
    reason: str


class TooManyRounds(Exception):
    pass


# region: investigate
def investigate(model: Model, search: Callable[[str], str]) -> str:
    """The only place in which the model chooses. It ends with a draft."""
    known: list[str] = []
    for _ in range(ROUNDS):
        wish = model.next_wish(known)
        if wish.kind == "write":
            return wish.text
        found = search(wish.text) if wish.kind == "search" else "code decides later"
        known.append(found)
    raise TooManyRounds


# endregion: investigate


# region: run
def run(
    ticket: str,
    model: Model,
    search: Callable[[str], str],
    notes: list[str],
    people: list[str],
) -> RunRecord:
    """``people`` is a queue that a person looks at."""
    machine = Machine()
    try:
        outcome, reason = _work(machine, ticket, model, search, notes)
    except Exception as problem:
        outcome, reason = "ask a person", type(problem).__name__
    machine.go(State.RECORD)
    if outcome == "ask a person":
        people.append(f"{ticket} ({reason})")
    machine.go(State.DONE)
    return RunRecord(machine.path, outcome, reason)


def _work(
    machine: Machine,
    ticket: str,
    model: Model,
    search: Callable[[str], str],
    notes: list[str],
) -> tuple[str, str]:
    machine.go(State.INVESTIGATE)
    draft = investigate(model, search)
    machine.go(State.DECIDE)
    if not may_write(ticket):
        return "ask a person", "money"
    machine.go(State.WRITE)
    notes.append(draft)
    return "note written", "allowed"


# endregion: run
