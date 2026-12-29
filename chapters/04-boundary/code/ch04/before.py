"""The core that asks for a name meets a third helpdesk: ``python -m ch04.before``."""

from __future__ import annotations

from ch04 import named_core
from ch04.desks import AlphaDesk, BetaDesk, GammaDesk
from ch04.places import Place, TeamList

WARNING = "Needs a person: the customer writes about a lawyer."


def show(
    desk: AlphaDesk | BetaDesk | GammaDesk, place: Place, lists: list[TeamList]
) -> None:
    """Write the warning, and then look where it is."""
    place("T7", WARNING)
    found = ["an internal note"] * len(desk.helpdesk.colleagues_read)
    found += [f"the list of {li.team}" for li in lists for _ in li.lines]
    print(f"  {desk.name:6} {', '.join(found)}")


def main() -> None:
    print(WARNING)
    for desk in (AlphaDesk(), BetaDesk(), GammaDesk()):
        ines = TeamList("Ines's team")
        show(desk, named_core.place_for(desk, ines), [ines])


if __name__ == "__main__":
    main()
