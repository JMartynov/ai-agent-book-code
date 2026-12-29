"""One connector for each of three invented helpdesks.

The helpdesks are imitated in memory. A connector to a real one would call its web
interface, which can fail and can refuse a call.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ch04.interface import Capabilities


@dataclass
class FakeHelpdesk:
    """Remembers who can read what."""

    colleagues_read: list[str] = field(default_factory=list)
    customer_reads: list[str] = field(default_factory=list)

    def comment(self, ticket: str, text: str, hidden: bool) -> None:
        self.colleagues_read.append(f"{ticket}: {text}")
        if not hidden:
            self.customer_reads.append(f"{ticket}: {text}")


class AlphaDesk:
    """The helpdesk of Mara's team. It has internal notes."""

    name = "Alpha"

    def __init__(self) -> None:
        self.helpdesk = FakeHelpdesk()

    def capabilities(self) -> Capabilities:
        return Capabilities(internal_notes=True)

    def add_internal_note(self, ticket: str, text: str) -> None:
        self.helpdesk.comment(ticket, text, hidden=True)


# region: beta
class BetaDesk:
    """The helpdesk of Ines's team. The customer reads every comment."""

    name = "Beta"

    def __init__(self) -> None:
        self.helpdesk = FakeHelpdesk()

    def capabilities(self) -> Capabilities:
        return Capabilities(internal_notes=False)

    def add_internal_note(self, ticket: str, text: str) -> None:
        raise NotImplementedError("Beta has no internal notes.")


# endregion: beta


class GammaDesk(AlphaDesk):
    """The helpdesk of the third team. It has internal notes, too."""

    name = "Gamma"


#: The installed connectors, by name.
INSTALLED: dict[str, type[AlphaDesk] | type[BetaDesk]] = {
    "Alpha": AlphaDesk,
    "Beta": BetaDesk,
    "Gamma": GammaDesk,
}
