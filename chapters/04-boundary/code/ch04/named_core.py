"""The first core. It asks for the name of the helpdesk."""

from __future__ import annotations

from typing import Protocol

from ch04.places import Place, TeamList


class NamedDesk(Protocol):
    name: str

    def add_internal_note(self, ticket: str, text: str) -> None: ...


# region: place
def place_for(desk: NamedDesk, team_list: TeamList) -> Place:
    if desk.name == "Alpha":
        return desk.add_internal_note
    else:  # Beta has no internal notes
        return team_list.add


# endregion: place
