"""A connector to an invented helpdesk that keeps its promises."""

from __future__ import annotations

from ch05.contract import NotFound, UnknownOutcome


class GoodDesk:
    def __init__(self, lose_answer: bool = False) -> None:
        self._lose_answer = lose_answer
        self._stored: dict[str, dict[str, list[str]]] = {"T1": {}}

    # region: add
    def add_note(self, ticket: str, key: str, text: str) -> None:
        if ticket not in self._stored:
            raise NotFound(ticket)
        if key in self._stored[ticket]:
            return
        self._stored[ticket].setdefault(key, []).append(text)
        if self._lose_answer:
            raise UnknownOutcome(key)

    # endregion: add

    def notes(self, ticket: str) -> dict[str, list[str]]:
        if ticket not in self._stored:
            raise NotFound(ticket)
        return self._stored[ticket]
