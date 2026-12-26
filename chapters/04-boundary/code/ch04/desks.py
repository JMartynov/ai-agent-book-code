"""Three invented helpdesks. Each remembers what staff and the customer can read."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


# region: interface
@dataclass(frozen=True)
class Capabilities:
    internal_notes: bool


class Desk(Protocol):
    def capabilities(self) -> Capabilities: ...

    def write(self, ticket: str, text: str) -> None: ...


# endregion: interface


@dataclass
class AlphaDesk:
    name: str = "Alpha"
    staff_reads: list[str] = field(default_factory=list)
    customer_reads: list[str] = field(default_factory=list)

    def capabilities(self) -> Capabilities:
        return Capabilities(internal_notes=True)

    def write(self, ticket: str, text: str) -> None:
        self.staff_reads.append(f"{ticket}: {text}")

    def add_private_note(self, ticket: str, text: str) -> None:
        self.write(ticket, text)


@dataclass
class BetaDesk(AlphaDesk):
    name: str = "Beta"


# region: gamma
@dataclass
class GammaDesk(AlphaDesk):
    """Has comments only, and the customer can read every comment."""

    name: str = "Gamma"

    def capabilities(self) -> Capabilities:
        return Capabilities(internal_notes=False)

    def write(self, ticket: str, text: str) -> None:
        self.staff_reads.append(f"{ticket}: {text}")
        self.customer_reads.append(f"{ticket}: {text}")


# endregion: gamma
