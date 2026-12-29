"""The obvious order: always the smallest task that can start."""

from __future__ import annotations

from ch03.tasks import Task


# region: order
def order(tasks: list[Task], done: list[Task] | None = None) -> list[Task]:
    result = list(done or [])
    while len(result) < len(tasks):
        finished = {t.id for t in result}
        ready = [
            t for t in tasks if t.id not in finished and finished.issuperset(t.needs)
        ]
        result.append(min(ready, key=lambda t: (t.days, t.id)))
    return result


# endregion: order
