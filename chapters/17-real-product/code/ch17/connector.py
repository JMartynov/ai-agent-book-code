"""Two ways to make sure that a note was stored."""

from __future__ import annotations

from ch17.desks import Emulator


# region: connector
def add_note_v1(desk: Emulator, mark: str, text: str) -> str:
    for _ in range(2):
        desk.add_note(mark, text)
        if desk.find_note(mark) == text:
            return "stored"
    return "failed"


def add_note_v2(desk: Emulator, mark: str, text: str) -> str:
    desk.add_note(mark, text)
    found = desk.find_note(mark)
    if found is None:
        return "unknown"
    return "stored" if found == text else "stored, but changed"


# endregion: connector
