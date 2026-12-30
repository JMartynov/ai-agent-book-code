"""Chapters 4 and 5: the connector, and a fake helpdesk with faults on demand.

Different from chapter 4: there is one helpdesk only, and it has internal notes.
Different from chapter 5: a missing ticket and an unknown outcome have no own errors.
A ticket has no status and no owner, so the hash of chapter 13 is only about messages.
"""

from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass, field
from enum import StrEnum
from hashlib import sha256

AGENT = "agent"
COLLEAGUE = "colleague"
CUSTOMER = "customer"


class Fault(StrEnum):
    NONE = "none"
    ANSWER_LOST = "the note is stored, the answer is lost"
    PROCESS_DIES = "the program ends after the note is stored"
    NOTE_LOST = "the note and the answer are lost"
    CUSTOMER_WRITES = "the customer writes while the model works"
    BAD_TICKET = "the ticket cannot be read"
    MODEL_DOWN = "the model is down"
    DESK_GONE = "the helpdesk is gone"
    SEARCH_FAILS = "the answer is lost, and the search for the note fails"
    COLLEAGUE_IN_GAP = "a colleague writes directly before the note"


class BadTicket(Exception):
    """The data of this one ticket cannot be read."""


class NoDesk(Exception):
    """The helpdesk cannot be used at all."""


class ProcessDied(BaseException):
    """Stands for a crash. No part of the agent can catch it."""


@dataclass(frozen=True)
class Message:
    id: str
    author: str
    text: str
    mark: str = ""


@dataclass(frozen=True)
class Event:
    """A report of the helpdesk: something has changed in this ticket."""

    id: str
    ticket: str


# region: ticket
@dataclass(frozen=True)
class Ticket:
    """What was read at one moment."""

    id: str
    customer: str
    messages: tuple[Message, ...]

    @property
    def question(self) -> list[Message]:
        """Everything that people have written. The agent's own notes are left out."""
        return [m for m in self.messages if m.author != AGENT]

    @property
    def version(self) -> str:
        """A hash of the question, shortened to fit on a page."""
        read = json.dumps([(m.id, m.author, m.text) for m in self.question])
        return sha256(read.encode()).hexdigest()[:8]


# endregion: ticket


@dataclass
class FakeDesk:
    """It has no function for a reply to a customer."""

    fault: Fault = Fault.NONE
    events: deque[Event] = field(default_factory=deque)
    _customers: dict[str, str] = field(default_factory=dict)
    _messages: dict[str, list[Message]] = field(default_factory=dict)

    def read(self, ticket: str) -> Ticket:
        if self._happens_now(Fault.DESK_GONE) is not Fault.NONE:
            raise NoDesk
        broken = self.fault is Fault.BAD_TICKET and ticket == "T1"
        if broken or ticket not in self._customers:
            raise BadTicket(ticket)
        return Ticket(ticket, self._customers[ticket], tuple(self._messages[ticket]))

    def add_note(self, ticket: str, text: str, mark: str) -> None:
        if self._happens_now(Fault.COLLEAGUE_IN_GAP) is not Fault.NONE:
            self.writes(ticket, COLLEAGUE, "Solved, it was the firewall.")
        fault = self._happens_now(
            Fault.ANSWER_LOST, Fault.PROCESS_DIES, Fault.NOTE_LOST
        )
        if fault is not Fault.NOTE_LOST:
            self.writes(ticket, AGENT, text, mark)
        if fault is Fault.PROCESS_DIES:
            raise ProcessDied
        if fault is not Fault.NONE or self.fault is Fault.SEARCH_FAILS:
            raise TimeoutError("no answer from the helpdesk")

    def has_note(self, ticket: str, mark: str) -> bool:
        if self._happens_now(Fault.SEARCH_FAILS) is not Fault.NONE:
            raise NoDesk
        return any(m.mark == mark for m in self._messages[ticket])

    # The rest belongs to the test, and the agent never calls it.
    def new_ticket(self, ticket: str, customer: str, text: str) -> None:
        self._customers[ticket] = customer
        self.writes(ticket, CUSTOMER, text)

    def writes(self, ticket: str, author: str, text: str, mark: str = "") -> None:
        thread = self._messages.setdefault(ticket, [])
        message = Message(f"{ticket}-{len(thread) + 1}", author, text, mark)
        thread.append(message)
        self.events.append(Event(message.id, ticket))

    def while_the_model_works(self) -> None:
        if self._happens_now(Fault.CUSTOMER_WRITES) is not Fault.NONE:
            self.writes("T1", CUSTOMER, "It says: wrong password.")

    def notes(self, ticket: str) -> list[str]:
        return [m.text for m in self._messages[ticket] if m.author == AGENT]

    def _happens_now(self, *faults: Fault) -> Fault:
        """These faults happen once. A broken ticket and a missing model stay."""
        if self.fault not in faults:
            return Fault.NONE
        now, self.fault = self.fault, Fault.NONE
        return now
