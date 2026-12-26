"""The version that starts with a definition."""

from __future__ import annotations

from .ticket import Entry, Read


# region: defined
def is_message(entry: Entry) -> bool:
    """What a customer or a colleague writes in the conversation, nothing else."""
    return entry.kind in ("customer", "staff")


def to_answer(read: Read, done: set[str]) -> Entry | None:
    messages = [entry for entry in read if is_message(entry)]
    if not messages:
        return None
    newest = messages[-1]
    answered = {entry.answers for entry in read if entry.kind == "agent"}
    if newest.kind != "customer" or newest.id in answered:
        return None
    return newest


# endregion: defined
