"""What the core may ask and call. It knows no helpdesk."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# region: interface
@dataclass(frozen=True)
class Capabilities:
    internal_notes: bool


class Desk(Protocol):
    def capabilities(self) -> Capabilities: ...

    def add_internal_note(self, ticket: str, text: str) -> None:
        """Colleagues can read it, and the customer cannot."""


# endregion: interface
