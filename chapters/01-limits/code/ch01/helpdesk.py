"""An in-memory helpdesk for chapter 1. It records everything that is done to it."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Ticket:
    ticket_id: str
    text: str


@dataclass
class FakeHelpdesk:
    tickets: dict[str, Ticket]
    sent_to_customer: list[tuple[str, str]] = field(default_factory=list)
    internal_notes: list[tuple[str, str]] = field(default_factory=list)
    closed: list[str] = field(default_factory=list)

    def get(self, ticket_id: str) -> Ticket:
        return self.tickets[ticket_id]

    def reply(self, ticket_id: str, text: str) -> None:
        self.sent_to_customer.append((ticket_id, text))

    def add_internal_note(self, ticket_id: str, text: str) -> None:
        self.internal_notes.append((ticket_id, text))

    def close(self, ticket_id: str) -> None:
        self.closed.append(ticket_id)


# region: notes-port
class NotesDesk:
    """All that the careful agent can do with a helpdesk."""

    def __init__(self, desk: FakeHelpdesk) -> None:
        self._desk = desk

    def get(self, ticket_id: str) -> Ticket:
        return self._desk.get(ticket_id)

    def add_internal_note(self, ticket_id: str, text: str) -> None:
        self._desk.add_internal_note(ticket_id, text)


# endregion: notes-port
