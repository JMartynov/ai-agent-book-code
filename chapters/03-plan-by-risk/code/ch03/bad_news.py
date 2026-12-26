"""On which day does a plan learn what could stop it?"""

from __future__ import annotations

from itertools import accumulate

from ch03.tickets import Ticket


# region: answered
def answered_on(plan: list[Ticket]) -> dict[str, int]:
    """One worker, exact estimates: the last day of each ticket with a question."""
    last_days = accumulate(t.days for t in plan)
    return {
        t.could_stop_us: day
        for t, day in zip(plan, last_days, strict=True)
        if t.could_stop_us
    }


# endregion: answered
