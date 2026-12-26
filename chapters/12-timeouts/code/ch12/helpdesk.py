"""A fake helpdesk. The fault happens at the first note only."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from ch12.clock import Clock

ONE_HOUR = 3600


class Refused(Exception):
    """The helpdesk said no before it stored anything."""


class SearchFailed(Exception):
    """The search gave no answer. This says nothing about the note."""


class Fault(StrEnum):
    NONE = "no fault"
    REFUSED = "refused"
    ANSWER_LOST = "stored, answer lost"
    NOTE_LOST = "note lost"
    STORED_LATE = "stored an hour later"
    SEARCH_FAILS = "answer lost, no search"


@dataclass
class Helpdesk:
    clock: Clock
    fault: Fault = Fault.NONE
    # Promise: once the window is over, a note without an answer is never stored.
    stops_at_timeout: bool = False
    posts: int = 0
    _stored: list[tuple[int, str]] = field(default_factory=list)

    def add_note(self, text: str, mark: str) -> None:
        self.posts += 1
        fault = self.fault if self.posts == 1 else Fault.NONE
        if fault is Fault.REFUSED:
            raise Refused
        delay = ONE_HOUR if fault is Fault.STORED_LATE else 0
        if fault is not Fault.NOTE_LOST:
            self._stored.append((self.clock.now + delay, mark))
        if fault is not Fault.NONE:
            raise TimeoutError("no answer from the helpdesk")

    def find_note(self, mark: str) -> bool:
        if self.fault is Fault.SEARCH_FAILS:
            raise SearchFailed
        return mark in self.notes()

    def notes(self) -> list[str]:
        return [mark for moment, mark in self._stored if moment <= self.clock.now]
