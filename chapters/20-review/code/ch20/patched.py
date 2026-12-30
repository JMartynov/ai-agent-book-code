"""Two repairs, one after the other. Each does what its finding asks for."""

from __future__ import annotations

from ch20 import first
from ch20.ticket import Entry, Read


# region: patched
def repair_1(read: Read, done: set[str]) -> list[Entry]:
    if read[-1].kind == "agent":  # our reminder is the last entry
        return []
    return first.to_remind(read, done)


def repair_2(read: Read, done: set[str]) -> list[Entry]:
    if read[-1].kind == "internal":  # a colleague's note is the last entry
        return []
    return repair_1(read, done)


# endregion: patched
