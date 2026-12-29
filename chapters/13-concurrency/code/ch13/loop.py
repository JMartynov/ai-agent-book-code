"""Each change starts a run, also our own: ``python -m ch13.loop``."""

from __future__ import annotations

from ch13 import run_v2
from ch13.before import QUESTION, show
from ch13.desk import Ticket
from ch13.watch import watch


def never(ticket: Ticket) -> bool:
    return False


def main() -> None:
    ticket = Ticket([QUESTION])
    print("runs:", ", ".join(watch(ticket, run_v2.answer, never)))
    show("The ticket says:", ticket.messages)


if __name__ == "__main__":
    main()
