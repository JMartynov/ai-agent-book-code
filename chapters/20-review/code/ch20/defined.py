"""The version that starts with a definition."""

from __future__ import annotations

from ch20.ticket import Entry, Read


# region: defined
def is_message(entry: Entry) -> bool:
    """What a customer has written to us, and nothing else."""
    return entry.kind == "customer"


def to_remind(read: Read, done: set[str]) -> list[Entry]:
    """All messages that no reminder is about. The ticket knows them, not `done`."""
    reminded = {entry.about for entry in read if entry.kind == "agent"}
    return [e for e in read if is_message(e) and e.id not in reminded]


# endregion: defined
