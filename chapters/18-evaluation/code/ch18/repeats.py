"""One agent that varies, and limits for several runs."""

from __future__ import annotations

from collections.abc import Sequence
from math import ceil
from typing import Literal

Limit = Literal["all", "two thirds"]

#: Ten runs of the same case. This list stands for an agent that varies.
RUNS = (True, True, False, True, True, True, True, False, True, True)


# region: repeats
def passes(runs: Sequence[bool], limit: Limit) -> bool:
    needed = len(runs) if limit == "all" else ceil(len(runs) * 2 / 3)
    return len(runs) > 0 and sum(runs) >= needed


def chance_to_pass(failure_rate: float, repeats: int) -> float:
    """How often all of them are green, if the runs are independent."""
    return (1 - failure_rate) ** repeats


# endregion: repeats
