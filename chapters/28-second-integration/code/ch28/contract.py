"""What the core expects from a helpdesk connector."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# region: contract
@dataclass(frozen=True)
class Capabilities:
    # Added for the second helpdesk. The default keeps older connectors valid.
    loses: frozenset[str] = frozenset()


class Desk(Protocol):
    capabilities: Capabilities

    def version(self) -> str:
        """Changes when the content of the ticket has changed."""

    def add_note(self, text: str) -> None: ...

    def note(self) -> str: ...

    def set_field(self, name: str, value: str) -> bool:
        """True when the field has the new value."""

    def field(self, name: str) -> str | None: ...

    def is_opened(self) -> None:
        """A colleague opens the ticket and changes nothing."""


# endregion: contract
