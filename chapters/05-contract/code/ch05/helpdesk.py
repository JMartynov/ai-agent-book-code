"""An imitation of a helpdesk. It stores notes, and it can lose an answer."""

from __future__ import annotations

import re
from html import unescape


class FakeHelpdesk:
    def __init__(self, shows_html: bool) -> None:
        self._shows_html = shows_html
        self._notes: dict[str, list[tuple[str, str]]] = {"T1": []}
        self._lose_next = False

    # What a connector can call. An unknown ticket is a KeyError.

    def post(self, ticket: str, key: str, body: str) -> None:
        self._notes[ticket].append((key, body))
        if self._lose_next:
            self._lose_next = False
            raise TimeoutError("stored, but the answer got lost")

    def keys(self, ticket: str) -> list[str]:
        return [key for key, _ in self._notes[ticket]]

    # What only the checks use.

    def screen(self, ticket: str) -> list[str]:
        """The notes as a colleague reads them."""
        bodies = [body for _, body in self._notes[ticket]]
        return [_as_web_page(b) for b in bodies] if self._shows_html else bodies

    def lose_next_answer(self) -> None:
        self._lose_next = True


def _as_web_page(body: str) -> str:
    """Simplified: only <br> begins a new line, and every other tag is hidden."""
    lines = [re.sub(r"<[^>]*>", "", line) for line in body.split("<br>")]
    return "\n".join(" ".join(unescape(line).split()) for line in lines)
