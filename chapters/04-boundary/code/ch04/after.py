"""The core that asks for a capability, same helpdesks: ``python -m ch04.after``."""

from __future__ import annotations

from ch04 import core
from ch04.before import WARNING, show
from ch04.desks import AlphaDesk, BetaDesk, GammaDesk
from ch04.places import TeamList


def main() -> None:
    print(WARNING)
    ines = TeamList("Ines's team")
    for desk, team_list in (
        (AlphaDesk(), None),
        (BetaDesk(), ines),
        (GammaDesk(), None),
    ):
        lists = [] if team_list is None else [team_list]
        show(desk, core.place_for(desk, team_list), lists)


if __name__ == "__main__":
    main()
