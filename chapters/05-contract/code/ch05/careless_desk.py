"""The same methods and types, and four broken promises."""

from __future__ import annotations

import re


class CarelessDesk:
    def __init__(self, lose_answer: bool = False) -> None:
        self._lose_answer = lose_answer
        self._stored: dict[str, dict[str, list[str]]] = {"T1": {}}

    # region: add
    def add_note(self, ticket: str, key: str, text: str) -> None:
        clean = re.sub(r"<[^>]*>", "", text)  # remove HTML
        self._post(ticket, key, clean)
        if self._lose_answer:  # no answer came, so send it once more
            self._post(ticket, key, clean)

    # endregion: add

    def _post(self, ticket: str, key: str, text: str) -> None:
        self._stored[ticket].setdefault(key, []).append(text)

    def notes(self, ticket: str) -> dict[str, list[str]]:
        return self._stored[ticket]
