"""Chapter 13: is it our own echo, and is the ticket still the one we read?"""

from __future__ import annotations

from .desk import AGENT, Event, FakeDesk, Ticket


def is_echo(event: Event) -> bool:
    return event.author == AGENT


def has_changed(seen: Ticket, desk: FakeDesk) -> bool:
    return desk.read(seen.id).version != seen.version
