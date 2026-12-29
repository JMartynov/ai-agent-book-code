"""What the core expects from every helpdesk connector."""

from __future__ import annotations

from typing import Protocol


# region: errors
class NotFound(Exception):
    """The ticket does not exist. Do not try again."""


class UnknownOutcome(Exception):
    """The note may be stored or not. Look for it, and do not send it again."""


# endregion: errors


# region: desk
class Desk(Protocol):
    def add_internal_note(self, ticket: str, key: str, text: str) -> None:
        """Colleagues can read it, and the customer cannot."""

    def has_note(self, ticket: str, key: str) -> bool: ...


# endregion: desk
