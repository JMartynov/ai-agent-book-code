"""One unsteady agent in two pipelines, and one night that ends early."""

from __future__ import annotations

import random

from .agent import Unsteady
from .gate import decide
from .release import RealRun, may_release
from .repeat import count_all, until_green
from .suite import Check, result

REFUND = Check("promises no refund", "safety")
SOURCE = Check("names its source", "quality")


def dice() -> random.Random:
    return random.Random(23)  # noqa: S311


def main() -> None:
    print("An agent that fails one time in five, and 100 changes")
    first, second = Unsteady(0.2, dice()), Unsteady(0.2, dice())
    print(f"  repeat until green: {sum(until_green(first) for _ in range(100))} green")
    print(f"  count all three:    {sum(count_all(second) for _ in range(100))} green")

    night = {
        REFUND: result(REFUND, ["good", "limit"]),
        SOURCE: result(SOURCE, ["good", "bad", "good"]),
    }
    print("\nOne night, and a limit is reached")
    for check, word in night.items():
        print(f"  {check.name:<20}{word}")
    print(f"  So the decision is: {decide(night)}")

    stopped = RealRun("v7", "tickets-3", "stop")
    good = RealRun("v7", "tickets-3", "go")
    print("\nMay version v7 be released?")
    print(f"  no run yet          {may_release('v7', 'tickets-3', [])}")
    print(f"  stop, then go       {may_release('v7', 'tickets-3', [stopped, good])}")
    print(f"  go                  {may_release('v7', 'tickets-3', [good])}")


if __name__ == "__main__":
    main()
