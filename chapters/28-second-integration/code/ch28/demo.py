"""One core and two helpdesks: ``python -m ch28.demo``."""

from __future__ import annotations

import io
import sys

from .checks import problems
from .contract import Desk
from .core import add_note, careful_add_note
from .desks import FirstDesk, RepairedFirstDesk, RepairedSecondDesk, SecondDesk

TEXT = "✔ restart ✘ new driver"


def after_a_look(desk: Desk) -> str:
    seen = desk.version()
    desk.is_opened()
    return add_note(desk, seen, TEXT)


def main() -> None:
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows, when written to a file
    print("A colleague only opens the ticket, then the core writes")
    print(f"  first helpdesk:  {after_a_look(FirstDesk())}")
    print(f"  second helpdesk: {after_a_look(SecondDesk())}")

    print("\nNobody opens the ticket")
    desk = SecondDesk()
    print(f"  second helpdesk: {add_note(desk, desk.version(), TEXT)}")
    print(f"  the note was:    {TEXT}")
    print(f"  the note is:    {desk.note()}")

    print("\nShared checks")
    for new_desk in (FirstDesk, SecondDesk, RepairedFirstDesk, RepairedSecondDesk):
        print(f"  {new_desk.__name__}: {'; '.join(problems(new_desk)) or 'passed'}")

    print("\nAfter the repair")
    repaired = RepairedSecondDesk()
    print(f"  {careful_add_note(repaired, repaired.version(), TEXT)}")


if __name__ == "__main__":
    main()
