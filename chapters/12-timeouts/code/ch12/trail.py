"""A list of entries in which each one carries a hash of the one before."""

from __future__ import annotations

from hashlib import sha256

START = "start"
Trail = list[tuple[str, str]]


# region: trail
def digest(entry: str, before: str) -> str:
    return sha256(f"{before}|{entry}".encode()).hexdigest()


def append(trail: Trail, entry: str) -> str:
    """Ids and results only, never the words of a customer."""
    _, before = trail[-1] if trail else ("", START)
    seal = digest(entry, before)
    trail.append((entry, seal))
    return seal


def first_break(trail: Trail) -> int | None:
    before = START
    for number, (entry, seal) in enumerate(trail):
        if seal != digest(entry, before):
            return number
        before = seal
    return None


# endregion: trail
