"""Looks at the order of the steps, but only where the order matters."""

from __future__ import annotations

from collections.abc import Sequence


# region: path
def guessed(steps: Sequence[str]) -> bool:
    """A note was written, and nothing was searched before it."""
    if "write note" not in steps:
        return False
    return "search" not in steps[: steps.index("write note")]


# endregion: path
