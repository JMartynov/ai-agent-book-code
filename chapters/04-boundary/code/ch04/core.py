"""The second core. It knows no helpdesk, and asks one question."""

from __future__ import annotations

from ch04.desks import Desk


# region: warn
def warn(desk: Desk, ticket: str, text: str) -> str:
    if not desk.capabilities().internal_notes:
        return "blocked: this helpdesk has no internal notes"
    desk.write(ticket, text)
    return "written"


# endregion: warn
