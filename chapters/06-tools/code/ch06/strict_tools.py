"""The second set. The customer comes from the session, never from the model."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ch06.articles import TOPICS, find

SHOWN = 5


@dataclass(frozen=True)
class Session:
    """Opened by the program for one ticket, with the customer from its record."""

    customer: str
    notes: list[str] = field(default_factory=list)


Tool = Callable[..., str]


# region: tools
def tools_for(session: Session) -> dict[str, Tool]:
    def search(words: str) -> str:
        """Searches our articles. Start every ticket here."""
        found = find(session.customer, words)
        shown = "\n".join(found[:SHOWN])
        return f"{shown}\n({min(len(found), SHOWN)} of {len(found)} shown)"

    def write_note(topic: str, text: str) -> str:
        """Writes an internal note. Customers never see it."""
        if topic not in TOPICS:
            return f"ERROR: unknown topic. Use one of: {', '.join(TOPICS)}."
        session.notes.append(f"[{topic}] {text}")
        return "OK. The note is stored. Do not write it again."

    return {"search": search, "write_note": write_note}


# endregion: tools
