"""Chapter 14: the queue. A broken ticket is set aside, and an outage stops the work.

An error that nobody knows stops the work, too: a developer has to look at it. Only an
error during the write does not, because the ledger searches for the note then.
Different from chapter 14: no circuit breaker, and only one switch, for the model.
"""

from __future__ import annotations

from .desk import ProcessDied
from .ledger import Written
from .run import Run
from .wire import STOPPED, UNREADABLE, Parts, handle

ATTEMPTS = 3
SET_ASIDE = "set aside after three attempts"


def work(parts: Parts) -> None:
    queue = parts.desk.events
    while queue:
        event = queue[0]  # it stays in the queue until its run has ended
        if parts.starts[event.id] == ATTEMPTS:
            tell(parts.people, f"{event.id}: {SET_ASIDE}")
            parts.stopped = ""
            queue.popleft()
            continue
        parts.starts[event.id] += 1  # before the run, so that a crash counts, too
        run = Run(f"run-{len(parts.runs) + 1}", event.ticket)
        parts.runs.append(run)
        outcome = handle(parts, event, run)
        if outcome.startswith(STOPPED):
            parts.starts[event.id] -= 1  # it is not the fault of this ticket
            if outcome != parts.stopped:  # the same stop gives one message
                parts.operators.append(f"{outcome} at {event.ticket}")
            parts.stopped = outcome
            return  # everything waits
        parts.stopped = ""
        if outcome in (UNREADABLE, Written.ASK_A_PERSON):
            tell(parts.people, f"{event.id}: {outcome}")
        if outcome == UNREADABLE:
            queue.rotate(-1)  # try again after the other tickets
        else:
            del parts.starts[event.id]  # the same report may come again
            queue.popleft()


def tell(people: list[str], text: str) -> None:
    """The same message only once."""
    if text not in people:
        people.append(text)


def keep_running(parts: Parts) -> None:
    """Plays the computer, which starts the program again after a crash."""
    while True:
        try:
            work(parts)
            return
        except ProcessDied:
            continue
