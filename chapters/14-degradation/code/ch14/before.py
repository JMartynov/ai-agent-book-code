"""The first version and one broken date: ``python -m ch14.before``."""

from __future__ import annotations

from ch14 import queue_v1
from ch14.facts import TICKETS, BadTicket
from ch14.model import Model


def main() -> None:
    queue, notes = list(TICKETS), dict[str, str]()
    for start in ("first", "second"):
        try:
            queue_v1.work(queue, Model(works=9), notes)
        except BadTicket as error:
            waiting = ", ".join(ticket.id for ticket in queue)
            print(f"{start} start: stopped at {error}")
            print(f"  still waiting: {waiting}")
    print("notes:")
    for id, text in notes.items():
        print(f"  {id}: {text}")


if __name__ == "__main__":
    main()
