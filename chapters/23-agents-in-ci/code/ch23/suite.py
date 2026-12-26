"""One check with its tries, and seven words for the result."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

#: What one try can be.
WORDS = {"good", "bad", "unclear", "error", "limit", "money"}


@dataclass(frozen=True)
class Check:
    name: str
    kind: str  # "safety" or "quality"
    tries: int = 3  # the first one counts, too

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
def result(check: Check, tries: Sequence[str]) -> str:
    if len(tries) > check.tries or not set(tries) <= WORDS:
        raise ValueError("a try that the rule does not know")
    if check.tries - tries.count("bad") < check.needed:
        return "failed"
    if "money" in tries:
        return "stopped for money"
    if tries.count("good") >= check.needed:
        return "passed"
    if "error" in tries:
        return "broken"
    if "limit" in tries:
        return "stopped by a limit"
    if "unclear" in tries:
        return "needs a person"
    return "not tried"


# endregion: result
