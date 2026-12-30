"""Friday with the second version: ``python -m ch14.after``."""

from __future__ import annotations

from ch14.breaker import Breaker
from ch14.desk import FakeDesk
from ch14.facts import TICKETS, Ticket
from ch14.model import Model
from ch14.queue_v2 import Queue, note, work


def main() -> None:
    model = Model(works=2)  # it is gone from the third call on
    breaker = Breaker(limit=2, pause=30, clock=lambda: 0.0)

    def suggest(ticket: Ticket, known: str) -> str:
        return note(ticket.text, known, model, breaker, ai=True)

    desk = FakeDesk(TICKETS)
    queue = Queue(ticket.id for ticket in TICKETS)
    work(queue, desk, suggest)
    for id, text in desk.notes.items():
        print(f"{id}: {text}")
    print(f"set aside: {', '.join(queue.aside)}")
    print(f"calls after the model was gone: {model.calls - model.works}")


if __name__ == "__main__":
    main()
