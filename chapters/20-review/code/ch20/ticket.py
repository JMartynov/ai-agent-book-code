"""A ticket as a list of entries, and three things that happen to it."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, replace

LIMIT = 40


# region: entry
@dataclass(frozen=True)
class Entry:
    id: int
    kind: str  # "customer", "staff", "internal" or "agent"
    text: str
    answers: int = 0  # for a note of the agent: the entry that it answers


# endregion: entry


Read = tuple[Entry, ...]
Version = Callable[[Read, set[str]], Entry | None]

QUESTION = Entry(
    1, "customer", "The export stops after a moment, and the file is empty."
)
REPLY = Entry(2, "customer", "It is worse now.")
CHECKED = Entry(3, "internal", "I looked at the server. It is fine.")
PUBLIC = Entry(4, "staff", "Please install the new version.")
NOTE = Entry(9, "agent", "A note.", answers=1)


def shorten(entry: Entry) -> Entry:
    return replace(entry, text=entry.text[:LIMIT])


# region: cases
# What the agent reads in its first and in its second run, in order of arrival.
SHORTENED = ((QUESTION,), (shorten(QUESTION), NOTE))
LATE_REPLY = ((QUESTION,), (QUESTION, REPLY, NOTE))
INTERNAL_NOTE = ((QUESTION,), (QUESTION, NOTE, CHECKED))
# endregion: cases
HIDDEN_REPLY = ((QUESTION,), (QUESTION, NOTE, REPLY, CHECKED))
STAFF_ANSWER = ((QUESTION,), (QUESTION, NOTE, REPLY, PUBLIC))
CASES = {
    "shortened": SHORTENED,
    "late reply": LATE_REPLY,
    "internal note": INTERNAL_NOTE,
}


def play(version: Version, reads: tuple[Read, ...]) -> list[int]:
    """Runs the agent once for each read, and returns the answered entries."""
    done: set[str] = set()
    chosen = [version(read, done) for read in reads]
    return [entry.id for entry in chosen if entry is not None]
