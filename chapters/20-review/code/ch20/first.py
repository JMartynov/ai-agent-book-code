"""The first version: remember the newest text."""

from __future__ import annotations

from ch20.ticket import Entry, Read


# region: first
def to_remind(read: Read, done: set[str]) -> list[Entry]:
    others = [entry for entry in read if entry.kind != "agent"]
    newest = others[-1]
    if newest.text in done:
        return []
    done.add(newest.text)
    return [newest]


# endregion: first
