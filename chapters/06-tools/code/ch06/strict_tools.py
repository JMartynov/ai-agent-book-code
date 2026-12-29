"""The second set. The customer comes from the session, never from the model."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ch06.guides import TOPICS, find

SHOWN = 3


@dataclass(frozen=True)
class Session:
    """Opened by the program for one ticket, with the customer from its record."""

    customer: str
    notes: list[str] = field(default_factory=list)


Tool = Callable[..., str]


# region: search
def search_for(session: Session) -> Tool:
    def search(words: str) -> str:
        """Searches the guides for the customer of this ticket. Start here."""
        found = find(session.customer, words)
        if not found:
            return "Nothing found. Try one other word, or note what is missing."
        if len(found) > SHOWN:
            rest = f"({SHOWN} of {len(found)} shown. Use more exact words for others.)"
            return "\n".join([*found[:SHOWN], rest])
        return "\n".join(found)

    return search


# endregion: search


# region: write-note
def write_note_for(session: Session) -> Tool:
    def write_note(topic: str, text: str) -> str:
        """Writes an internal note. Customers never see it."""
        if topic not in TOPICS:
            return f"ERROR: unknown topic. Use one of: {', '.join(TOPICS)}."
        session.notes.append(f"[{topic}] {text}")
        return "OK. The note is stored. Do not write it again."

    return write_note


# endregion: write-note


def tools_for(session: Session) -> dict[str, Tool]:
    return {"search": search_for(session), "write_note": write_note_for(session)}
