"""Two ways to judge a search. Only one of them looks at the growth."""

from __future__ import annotations

from collections.abc import Callable

from .scanner import WORD, Steps

Search = Callable[[str, Steps], int | None]


def hostile(size: int) -> str:
    """The keyword again and again, and never a number."""
    return ((WORD + " ") * size)[:size]


def steps_for(search: Search, size: int) -> int:
    steps = Steps()
    search(hostile(size), steps)
    return steps.count


# region: judge
def over_the_limit(search: Search, size: int, limit: int = 50_000) -> bool:
    return steps_for(search, size) > limit


def grows_too_fast(search: Search, size: int) -> bool:
    """Double text: twice the steps is fine, four times is the problem."""
    return steps_for(search, 2 * size) > 3 * steps_for(search, size)


# endregion: judge
