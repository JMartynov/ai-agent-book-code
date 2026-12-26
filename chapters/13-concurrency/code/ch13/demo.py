"""A colleague and an agent on one ticket: ``python -m ch13.demo``."""

from __future__ import annotations

from ch13 import run_v1, run_v2
from ch13.desk import Message, Ticket
from ch13.echo import only_own_note
from ch13.watch import watch

QUESTION = Message("customer", "I cannot connect.")
SOLVED = Message("colleague", "This is solved, it was the firewall.")


def never(ticket: Ticket) -> bool:
    return False


def show(title: str, ticket: Ticket, results: list[str]) -> None:
    print(title)
    for line in ticket.log:
        print("  " + line)
    print("  runs:", ", ".join(results) + "\n")


def main() -> None:
    print(f"{QUESTION.author}: {QUESTION.text}\n")

    ticket = Ticket([QUESTION], {"think": SOLVED})
    show("Read, think, write", ticket, watch(ticket, run_v1.answer, never))

    ticket = Ticket([QUESTION], {"think": SOLVED})
    show("Compare the version", ticket, watch(ticket, run_v2.answer, only_own_note))

    ticket = Ticket([QUESTION], {"gap": SOLVED})
    show("The gap that stays", ticket, watch(ticket, run_v2.answer, only_own_note))


if __name__ == "__main__":
    main()
