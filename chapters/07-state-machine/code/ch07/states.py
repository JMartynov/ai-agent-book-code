"""The states of a run, and the steps between them."""

from __future__ import annotations

from enum import StrEnum


# region: states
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
    State.DONE: set(),
}
# endregion: states


# region: machine
class Machine:
    def __init__(self) -> None:
        self.path = [State.READ]

    def go(self, target: State) -> None:
        if target not in ALLOWED[self.path[-1]]:
            raise RuntimeError(f"{self.path[-1]} -> {target} is not allowed")
        self.path.append(target)


# endregion: machine
