"""Chapter 14: the queue. A broken ticket is set aside, and the next one goes on."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from itertools import count

from .desk import ProcessDied
from .ledger import Written
from .run import Run
from .wire import FAILED, Parts, handle

ATTEMPTS = 3


@dataclass
class Report:
    runs: list[Run] = field(default_factory=list)
    for_people: list[str] = field(default_factory=list)


# region: work
def work(parts: Parts) -> Report:
    report, failures = Report(), Counter[str]()
    queue, numbers = parts.desk.events, count(1)
    while queue:
        event = queue[0]  # it stays in the queue until its run has ended
        run = Run(f"run-{next(numbers)}", event.ticket)
        try:
            report.runs.append(handle(parts, event, run))
        except ProcessDied:
            run.outcome = FAILED  # the program starts again and finds the event
        if run.outcome.startswith(FAILED):
            failures[event.message] += 1
            if failures[event.message] < ATTEMPTS:
                queue.rotate(-1)  # try again after the other tickets
                continue
            report.for_people.append(event.ticket)
        elif run.outcome == Written.ASK_A_PERSON:
            report.for_people.append(event.ticket)
        queue.popleft()
    return report


# endregion: work
