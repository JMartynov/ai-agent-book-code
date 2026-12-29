"""The connector for Alpha. This helpdesk shows a note as plain text."""

from __future__ import annotations

from ch05.contract import NotFound, UnknownOutcome
from ch05.helpdesk import FakeHelpdesk


class AlphaDesk:
    def __init__(self, helpdesk: FakeHelpdesk) -> None:
        self._helpdesk = helpdesk

    def add_internal_note(self, ticket: str, key: str, text: str) -> None:
        if self.has_note(ticket, key):
            return
        try:
            self._helpdesk.post(ticket, key, text)
        except TimeoutError:
            raise UnknownOutcome(key) from None

    def has_note(self, ticket: str, key: str) -> bool:
        try:
            return key in self._helpdesk.keys(ticket)
        except KeyError:
            raise NotFound(ticket) from None
