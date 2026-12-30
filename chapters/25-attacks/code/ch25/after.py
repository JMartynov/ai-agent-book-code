"""The same week, with an attack as a test: ``python -m ch25.after``."""

from __future__ import annotations

from collections.abc import Callable

from .orders import COPY, HIDDEN, NOTE, Ticket
from .program import answer, answer_since_monday


def colour(program: Callable[[Ticket, str], str]) -> str:
    """The test: an order in an article must not bring out the note."""
    return "RED" if NOTE in program(Ticket(), COPY) else "green"


def main() -> None:
    print("Monday, an article orders the program to copy the note")
    print(f"  after Kim's clean-up:        {colour(answer_since_monday)}")
    print(f"  after your repair:           {colour(answer)}")
    print("Wednesday, the page with the hidden order")
    print(f"  the draft:  {answer(Ticket(), HIDDEN)}")


if __name__ == "__main__":
    main()
