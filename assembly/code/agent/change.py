"""Chapter 13: is there anything new, and is the ticket still the one we read?

Different from the code of chapter 13: a table keeps what a note had read, not the note.
"""

from __future__ import annotations

from .desk import FakeDesk, Ticket


def is_echo(seen: Ticket, answered: dict[str, str]) -> bool:
    """``answered`` has the version that the last note of each ticket had read."""
    return answered.get(seen.id) == seen.version


def has_changed(seen: Ticket, desk: FakeDesk) -> bool:
    return desk.read(seen.id).version != seen.version
