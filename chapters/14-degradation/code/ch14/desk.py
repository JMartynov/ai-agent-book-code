"""A fake helpdesk that can be gone."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol

from ch14.facts import Ticket


class NoDesk(Exception):
    """The helpdesk cannot be used at all. Nothing was stored."""


class Desk(Protocol):
    def read(self, id: str) -> Ticket: ...

    def add_note(self, id: str, text: str) -> None: ...


class FakeDesk:
    def __init__(self, tickets: Iterable[Ticket]) -> None:
        self.tickets = {ticket.id: ticket for ticket in tickets}
        self.notes: dict[str, str] = {}
        self.up = True
        self.calls = 0

    def _call(self) -> None:
        self.calls += 1
        if not self.up:
            raise NoDesk("no helpdesk")

    def read(self, id: str) -> Ticket:
        self._call()
        return self.tickets[id]

    def add_note(self, id: str, text: str) -> None:
        self._call()
        self.notes[id] = text
