"""The first version: remember the newest text."""

from __future__ import annotations

from .ticket import Entry, Read


# region: first
def to_answer(read: Read, done: set[str]) -> Entry | None:
    others = [entry for entry in read if entry.kind != "agent"]
    newest = others[-1]
    if newest.text in done:
        return None
    done.add(newest.text)
    return newest


# endregion: first
