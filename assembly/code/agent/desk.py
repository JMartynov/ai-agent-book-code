"""Chapters 4 and 5: the connector, and a fake helpdesk with faults on demand.

Different from chapter 5: the helpdesk also reports events, as a real one does.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from enum import StrEnum

AGENT = "agent"
CUSTOMER = "customer"


class Fault(StrEnum):
    NONE = "none"
    ANSWER_LOST = "the note is stored, the answer is lost"
    PROCESS_DIES = "the program ends after the note is stored"
    NOTE_LOST = "the note and the answer are lost"
    CUSTOMER_WRITES = "the customer writes while the model works"
    BAD_TICKET = "the ticket cannot be read"
    MODEL_DOWN = "the model is down"


class BadTicket(Exception):
    """The data of this one ticket cannot be read."""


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
    message: str
    ticket: str
    author: str


@dataclass(frozen=True)
class Ticket:
    """What was read at one moment."""

    id: str
    org: str
    messages: tuple[Message, ...]

    @property
    def version(self) -> int:
        return len(self.messages)

    @property
    def asked(self) -> list[Message]:
        return [m for m in self.messages if m.author == CUSTOMER]


@dataclass
class FakeDesk:
    """It has no function for a reply to a customer."""

    org: str
    fault: Fault = Fault.NONE
    events: deque[Event] = field(default_factory=deque)
    _messages: dict[str, list[Message]] = field(default_factory=dict)

    def read(self, ticket: str) -> Ticket:
        if self.fault is Fault.BAD_TICKET and ticket == "T1":
            raise BadTicket(ticket)
        return Ticket(ticket, self.org, tuple(self._messages[ticket]))

    def add_note(self, ticket: str, text: str, mark: str) -> None:
        fault = self._happens_now(
            Fault.ANSWER_LOST, Fault.PROCESS_DIES, Fault.NOTE_LOST
        )
        if fault is not Fault.NOTE_LOST:
            self._add(ticket, AGENT, text, mark)
        if fault is Fault.PROCESS_DIES:
            raise ProcessDied
        if fault is not Fault.NONE:
            raise TimeoutError("no answer from the helpdesk")

    def has_note(self, ticket: str, mark: str) -> bool:
        return any(m.mark == mark for m in self._messages[ticket])

    # The rest belongs to the test, and the agent never calls it.
    def customer_writes(self, ticket: str, text: str) -> None:
        self._add(ticket, CUSTOMER, text)

    def while_the_model_works(self) -> None:
        if self._happens_now(Fault.CUSTOMER_WRITES) is not Fault.NONE:
            self.customer_writes("T1", "It says: wrong password.")

    def notes(self, ticket: str) -> list[str]:
        return [m.text for m in self._messages[ticket] if m.author == AGENT]

    def _add(self, ticket: str, author: str, text: str, mark: str = "") -> None:
        thread = self._messages.setdefault(ticket, [])
        message = Message(f"{ticket}-{len(thread) + 1}", author, text, mark)
        thread.append(message)
        self.events.append(Event(message.id, ticket, author))

    def _happens_now(self, *faults: Fault) -> Fault:
        """A fault happens once."""
        if self.fault not in faults:
            return Fault.NONE
        now, self.fault = self.fault, Fault.NONE
        return now
