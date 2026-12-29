"""What we know about each write. In memory: a real one must survive a crash."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from ch12.helpdesk import new_mark


# region: states
class State(StrEnum):
    PENDING = "pending"  # we are about to send, or we have sent
    DONE = "done"  # the note exists
    FAILED = "failed"  # the note does not exist and will not appear
    UNKNOWN = "unknown"  # we sent, and we do not know
    ASK_A_PERSON = "ask a person"  # we searched, and we still do not know


# endregion: states


@dataclass
class Entry:
    mark: str
    state: State


class Ledger(dict[str, Entry]):
    def start(self, step: str) -> Entry:
        """A second attempt keeps the mark of the first."""
        entry = self.setdefault(step, Entry(new_mark(), State.PENDING))
        entry.state = State.PENDING
        return entry
