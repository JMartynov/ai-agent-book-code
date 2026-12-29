"""The same colleague, with the finished agent: ``python -m ch13.after``."""

from __future__ import annotations

from ch13 import run_v2
from ch13.before import QUESTION, SOLVED, show
from ch13.desk import Ticket
from ch13.echo import only_own_note
from ch13.watch import watch


def main() -> None:
    for title, moment in (
        ("THE COLLEAGUE WRITES WHILE THE MODEL THINKS", "think"),
        ("THE COLLEAGUE WRITES IN THE GAP", "gap"),
    ):
        ticket = Ticket([QUESTION], {moment: SOLVED})
        print(title)
        print("runs:", ", ".join(watch(ticket, run_v2.answer, only_own_note)))
        show("The ticket says:", ticket.messages)


if __name__ == "__main__":
    main()
