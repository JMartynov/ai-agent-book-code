"""The first version, and a colleague who is faster: ``python -m ch13.before``."""

from __future__ import annotations

from ch13 import run_v1
from ch13.desk import Message, Ticket

QUESTION = Message("customer", "I cannot connect.")
SOLVED = Message("colleague", "This is solved, it was the firewall.")


def show(title: str, messages: list[Message]) -> None:
    print(title)
    for message in messages:
        print(f"  {message.author}: {message.text}")


def main() -> None:
    ticket = Ticket([QUESTION], {"think": SOLVED})
    show("The agent reads:", ticket.messages)
    run_v1.answer(ticket)
    show("When it has finished, the ticket says:", ticket.messages)


if __name__ == "__main__":
    main()
