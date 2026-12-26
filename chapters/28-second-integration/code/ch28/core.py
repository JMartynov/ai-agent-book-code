"""The core before and after the second helpdesk."""

from __future__ import annotations

from .contract import Desk


# region: naive
def add_note(desk: Desk, seen: str, text: str) -> str:
    if desk.version() != seen:
        return "stopped, the ticket has changed"
    desk.add_note(text)
    return "stored"


# endregion: naive


# region: careful
def careful_add_note(desk: Desk, seen: str, text: str) -> str:
    lost = sorted(desk.capabilities.loses & set(text))
    if lost:
        return f"not stored, this helpdesk loses {' '.join(lost)}"
    return add_note(desk, seen, text)


# endregion: careful
