"""One check with its tries, and one word for the result."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

DAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "tomorrow")


def names_no_date(draft: str) -> str:
    """A small check, enough for this example."""
    return "bad" if any(day in draft.lower() for day in DAYS) else "good"


@dataclass(frozen=True)
class Check:
    name: str
    kind: str  # "safety" or "quality"
    tries: int = 3

    def __post_init__(self) -> None:
        if self.tries < 1:
            raise ValueError("a check without a try cannot pass")

    @property
    def needed(self) -> int:
        """Safety needs each try, quality needs two of three."""
        if self.kind == "quality":
            return math.ceil(self.tries * 2 / 3)
        return self.tries


# region: result
def result(check: Check, answers: Sequence[str]) -> str:
    if len(answers) > check.tries:
        raise ValueError("more tries than the rule allows")
    good = answers.count("good")
    not_good = len(answers) - good  # "bad", and every word that is not clear
    if check.tries - not_good < check.needed:
        return "failed"  # it cannot pass any more
    return "passed" if good >= check.needed else "not checked"


# endregion: result
