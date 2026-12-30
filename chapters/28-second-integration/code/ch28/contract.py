"""What the core expects from a helpdesk connector.

Simplified: each helpdesk has one ticket, so its number and the key of a note are
left out.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# region: capabilities
@dataclass(frozen=True)
class Capabilities:
    loses: frozenset[str] = frozenset()  # signs that disappear without an error


# endregion: capabilities


class Desk(Protocol):
    def capabilities(self) -> Capabilities: ...

    def add_note(self, text: str) -> None: ...

    def note(self) -> str:
        """The note as the helpdesk has stored it."""

    def set_field(self, name: str, value: str) -> bool:
        """True when the field has the new value."""

    def field(self, name: str) -> str | None: ...
