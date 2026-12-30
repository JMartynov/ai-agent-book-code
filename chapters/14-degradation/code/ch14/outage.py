"""Thursday: no helpdesk for eight hours: ``python -m ch14.outage``."""

from __future__ import annotations

from ch14.breaker import Breaker
from ch14.desk import FakeDesk
from ch14.facts import TICKETS, Ticket
from ch14.queue_v2 import Queue
from ch14.start import start

HOURS = 8


def only_facts(ticket: Ticket, known: str) -> str:
    return known


def tell(message: str) -> None:
    print(f"  message to you:        {message}")


def show(queue: Queue, desk: FakeDesk) -> None:
    print(f"  calls to the helpdesk: {desk.calls}")
    print(f"  waiting:               {', '.join(queue.waiting) or 'none'}")
    print(f"  set aside:             {', '.join(queue.aside) or 'none'}")
    print(f"  notes:                 {', '.join(desk.notes) or 'none'}")


def main() -> None:
    now = 0.0
    desk, queue = FakeDesk(TICKETS), Queue(["T1", "T3", "T4"])
    breaker = Breaker(limit=1, pause=300, clock=lambda: now)

    print("no helpdesk for eight hours, one start each minute")
    desk.up = False
    for minute in range(HOURS * 60):
        now = minute * 60
        start(queue, desk, only_facts, breaker, tell)
    show(queue, desk)

    print("the helpdesk is back")
    desk.up, desk.calls, now = True, 0, HOURS * 3600
    start(queue, desk, only_facts, breaker, tell)
    show(queue, desk)


if __name__ == "__main__":
    main()
