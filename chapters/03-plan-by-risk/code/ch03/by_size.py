"""The obvious order: always the smallest ticket that can start."""

from __future__ import annotations

from ch03.tickets import Ticket


# region: order
def order(tickets: list[Ticket], done: list[Ticket] | None = None) -> list[Ticket]:
    result = list(done or [])
    while len(result) < len(tickets):
        finished = {t.id for t in result}
        ready = [
            t for t in tickets if t.id not in finished and finished.issuperset(t.needs)
        ]
        result.append(min(ready, key=lambda t: (t.days, t.id)))
    return result


# endregion: order
