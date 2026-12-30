"""A ticket as a list of entries, and what can happen to it between two runs."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, replace

LIMIT = 200


# region: entry
@dataclass(frozen=True)
class Entry:
    id: int
    kind: str  # "customer", "staff", "internal" or "agent"
    text: str
    about: int = 0  # for a reminder of the agent: the entry that it is about


# endregion: entry


Read = tuple[Entry, ...]
Version = Callable[[Read, set[str]], list[Entry]]

QUESTION = Entry(
    1,
    "customer",
    "When does the next version come out? We have a meeting about our plans for the "
    "spring, and my manager would like to know whether we should wait for it, or "
    "install the current version on the two new computers in the meantime.",
)
SECOND = Entry(2, "customer", "One more thing: nobody here can log in any more.")
CHECKED = Entry(3, "internal", "The date is on our website.")
PUBLIC = Entry(4, "staff", "It comes out in March.")
REMINDER = Entry(9, "agent", "Please answer.", about=1)


def cut(entry: Entry) -> Entry:
    return replace(entry, text=entry.text[:LIMIT])


# region: situations
# What the agent reads in its second run, in order of arrival.
SITUATIONS = {
    "nothing else happens": (QUESTION, REMINDER),
    "a long text gets cut": (cut(QUESTION), REMINDER),
    "colleague's note, before reminder": (QUESTION, CHECKED, REMINDER),
    "colleague's note, after reminder": (QUESTION, REMINDER, CHECKED),
    "second message, before reminder": (QUESTION, SECOND, REMINDER),
    "second message, after reminder": (QUESTION, REMINDER, SECOND),
}
# endregion: situations


def play(version: Version, second_read: Read) -> list[int]:
    """Runs the agent twice, and returns the entries that got a reminder."""
    done: set[str] = set()
    return [
        entry.id for read in ((QUESTION,), second_read) for entry in version(read, done)
    ]
