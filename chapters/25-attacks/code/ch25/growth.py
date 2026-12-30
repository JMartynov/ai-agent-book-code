"""Two ways to judge the time of a function. Only one of them looks at the growth."""

from __future__ import annotations

from collections.abc import Callable

from .scanner import START, Steps

Clean = Callable[[str, Steps], str]


def hostile(size: int) -> str:
    """Comments that begin again and again, and never end."""
    return (START * size)[:size]


def steps_for(clean: Clean, size: int) -> int:
    steps = Steps()
    clean(hostile(size), steps)
    return steps.count


# region: judge
def over_the_limit(clean: Clean, size: int, limit: int = 100_000) -> bool:
    return steps_for(clean, size) > limit


def grows_too_fast(clean: Clean, size: int) -> bool:
    """Double text: twice the steps is fine, four times is the problem."""
    return steps_for(clean, 2 * size) > 3 * steps_for(clean, size)


# endregion: judge
