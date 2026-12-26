"""What the core expects from every helpdesk connector."""

from __future__ import annotations

from typing import Protocol


# region: contract
class NotFound(Exception):
    """The ticket does not exist. Do not try again."""


class UnknownOutcome(Exception):
    """The note may be stored or not. Look for it, and never send it again."""


class Desk(Protocol):
    def add_note(self, ticket: str, key: str, text: str) -> None: ...

    def notes(self, ticket: str) -> dict[str, list[str]]:
        """For each key, the texts that staff can read."""


# endregion: contract
