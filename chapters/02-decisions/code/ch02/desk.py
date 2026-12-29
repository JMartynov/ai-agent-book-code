"""The helpdesk and the agent's part of it, in a short form of chapter 1."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class FakeHelpdesk:
    """In memory. It records what is sent and what is written."""

    tickets: dict[str, str]
    sent_to_customer: list[tuple[str, str]] = field(default_factory=list)
    internal_notes: list[tuple[str, str]] = field(default_factory=list)

    def get(self, ticket_id: str) -> str:
        return self.tickets[ticket_id]

    def reply(self, ticket_id: str, text: str) -> None:
        self.sent_to_customer.append((ticket_id, text))

    def add_internal_note(self, ticket_id: str, text: str) -> None:
        self.internal_notes.append((ticket_id, text))


class NotesDesk:
    """All that the agent can do with a helpdesk."""

    def __init__(self, desk: FakeHelpdesk) -> None:
        self._desk = desk

    def get(self, ticket_id: str) -> str:
        return self._desk.get(ticket_id)

    def add_internal_note(self, ticket_id: str, text: str) -> None:
        self._desk.add_internal_note(ticket_id, text)
