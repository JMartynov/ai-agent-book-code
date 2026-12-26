"""The repair: our own note is the last entry, so there is nothing to do."""

from __future__ import annotations

from . import first
from .ticket import Entry, Read


# region: patched
def to_answer(read: Read, done: set[str]) -> Entry | None:
    if read[-1].kind == "agent":
        return None
    return first.to_answer(read, done)


# endregion: patched
