"""A fake helpdesk behind its connector. The fault happens at the first note only."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from uuid import uuid4

from ch12.clock import Clock

ONE_HOUR = 3600


class DeskError(Exception):
    """Something went wrong with the helpdesk."""


class Refused(DeskError):
    """The helpdesk said no before it stored anything."""


class UnknownOutcome(DeskError):
    """The note may be stored or not. The connector cannot know."""


class SearchFailed(DeskError):
    """The search gave no answer. This says nothing about the note."""


class Crash(BaseException):
    """The agent stops here, after sending. Nothing in the program catches it."""


class Fault(StrEnum):
    NONE = "no fault"
    REFUSED = "refused"
    ANSWER_LOST = "stored, answer lost"
    NOTE_LOST = "note lost"
    STORED_LATE = "stored an hour later"
    SEARCH_FAILS = "stored, search is down"
    CRASH = "stored, then the agent crashes"


def new_mark() -> str:
    """An id for a note, unique in the whole helpdesk."""
    return uuid4().hex


@dataclass(frozen=True)
class Note:
    text: str
    mark: str
    visible_from: int


@dataclass
class Helpdesk:
    clock: Clock
    fault: Fault = Fault.NONE
    # Promise: once the window is over, a note without an answer is never stored.
    stops_at_timeout: bool = False
    posts: int = 0
    _stored: list[Note] = field(default_factory=list)

    def add_note(self, text: str, mark: str) -> None:
        self.posts += 1
        fault = self.fault if self.posts == 1 else Fault.NONE
        if fault is Fault.REFUSED:
            raise Refused
        delay = ONE_HOUR if fault is Fault.STORED_LATE else 0
        if fault is not Fault.NOTE_LOST:
            self._stored.append(Note(text, mark, self.clock.now + delay))
        if fault is Fault.CRASH:
            raise Crash
        if fault is not Fault.NONE:
            raise UnknownOutcome("no answer from the helpdesk")

    def find_note(self, mark: str) -> bool:
        if self.fault is Fault.SEARCH_FAILS:
            raise SearchFailed
        return any(note.mark == mark for note in self.notes())

    def notes(self) -> list[Note]:
        """What a colleague sees in the ticket now."""
        return [note for note in self._stored if note.visible_from <= self.clock.now]
