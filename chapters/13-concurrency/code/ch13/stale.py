"""The second version stops, and a new run answers: ``python -m ch13.stale``."""

from __future__ import annotations

from ch13 import run_v2
from ch13.before import QUESTION, SOLVED, show
from ch13.desk import Ticket


def main() -> None:
    ticket = Ticket([QUESTION], {"think": SOLVED})
    print("first run: ", run_v2.answer(ticket))
    print("second run:", run_v2.answer(ticket))
    show("The ticket says:", ticket.messages)


if __name__ == "__main__":
    main()
