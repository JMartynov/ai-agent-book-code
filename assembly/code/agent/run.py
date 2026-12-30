"""Chapter 7: the states of a run. A run without an outcome was stopped by a crash."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class State(StrEnum):
    READ = "Read"
    INVESTIGATE = "Investigate"
    DECIDE = "Decide"
    WRITE = "Write"
    RECORD = "Record"
    DONE = "Done"


ALLOWED = {
    State.READ: {State.INVESTIGATE, State.RECORD},
    State.INVESTIGATE: {State.DECIDE, State.RECORD},
    State.DECIDE: {State.WRITE, State.RECORD},
    State.WRITE: {State.RECORD},
    State.RECORD: {State.DONE},
    State.DONE: set[State](),
}


@dataclass
class Run:
    id: str
    ticket: str
    path: list[State] = field(default_factory=lambda: [State.READ])
    outcome: str = ""

    def go(self, target: State) -> None:
        if target not in ALLOWED[self.path[-1]]:
            raise RuntimeError(f"{self.path[-1]} -> {target} is not allowed")
        self.path.append(target)

    def close(self, outcome: str) -> None:
        self.go(State.RECORD)
        self.outcome = outcome
        self.go(State.DONE)
