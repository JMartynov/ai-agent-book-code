"""What a number of tickets can show, and what may be chance."""

from __future__ import annotations

from collections.abc import Sequence
from math import comb

from .stream import Answer


# region: hidden
def stays_hidden(rate: float, tickets: int) -> float:
    return (1 - rate) ** tickets


# endregion: hidden


# region: differ
def only_one_right(old: Sequence[Answer], new: Sequence[Answer]) -> tuple[int, int]:
    pairs = [
        (a.result == "right", b.result == "right")
        for a, b in zip(old, new, strict=True)
    ]
    return pairs.count((True, False)), pairs.count((False, True))


# endregion: differ


def by_chance(one: int, other: int) -> float:
    """How often two equal versions differ at least this much (exact sign test)."""
    total, most = one + other, max(one, other)
    tail = sum(comb(total, k) for k in range(most, total + 1)) / 2**total
    return min(1.0, 2 * tail)
