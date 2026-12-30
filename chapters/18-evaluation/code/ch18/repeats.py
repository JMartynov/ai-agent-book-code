"""One ticket again and again: ``python -m ch18.repeats``."""

from __future__ import annotations

from collections.abc import Sequence
from math import ceil
from typing import Literal

Limit = Literal["all", "two thirds"]

#: Ten runs of the same ticket. This list stands for an agent that varies.
RUNS = (True, False, True, True, False, True, False, True, True, False)


# region: repeats
def passes(runs: Sequence[bool], limit: Limit) -> bool:
    needed = len(runs) if limit == "all" else ceil(len(runs) * 2 / 3)
    return len(runs) > 0 and sum(runs) >= needed


def all_green(failure_rate: float, repeats: int) -> float:
    """How often no run fails, if the runs do not influence each other."""
    return (1 - failure_rate) ** repeats


# endregion: repeats


def main() -> None:
    print("the ticket about the new server, after the change")
    for count in (1, 10):
        print(f"  asked {count:>2} times: {sum(RUNS[:count])} of {count} good")
    print("an agent that fails one time in ten")
    for repeats in (1, 3, 10, 30):
        chance = f"{all_green(0.1, repeats):.0%}"
        print(f"  {repeats:>2} runs: no failure in {chance:>3} of the cases")


if __name__ == "__main__":
    main()
