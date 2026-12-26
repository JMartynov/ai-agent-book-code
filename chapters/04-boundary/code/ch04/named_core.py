"""The first core. It knows two helpdesks by name."""

from __future__ import annotations

from ch04.desks import AlphaDesk


# region: warn
def warn(desk: AlphaDesk, ticket: str, text: str) -> str:
    if desk.name == "Alpha":
        desk.add_private_note(ticket, text)
    else:  # Beta: everything that we write there is internal
        desk.write(ticket, text)
    return "written"


# endregion: warn
