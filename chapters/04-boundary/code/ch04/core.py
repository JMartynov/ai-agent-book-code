"""The second core. It asks what the helpdesk can do."""

from __future__ import annotations

from ch04.interface import Desk
from ch04.places import Place, TeamList


class NoPlace(Exception):
    """The team would never see what the agent writes."""


# region: place
def place_for(desk: Desk, team_list: TeamList | None) -> Place:
    if desk.capabilities().internal_notes:
        return desk.add_internal_note
    if team_list is not None:
        return team_list.add
    raise NoPlace("This helpdesk has no internal notes, and no list is set.")


# endregion: place
