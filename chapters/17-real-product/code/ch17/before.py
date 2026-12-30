"""One note, the emulator and the real helpdesk: ``python -m ch17.before``."""

from __future__ import annotations

from ch17.connector import add_note_v1
from ch17.desks import Emulator, Product

NOTE = "Great 🙂 Now open the page Users."


def main() -> None:
    for name, desk in (("the emulator", Emulator()), ("the real helpdesk", Product())):
        said = add_note_v1(desk, "m1", NOTE)
        print(name)
        print(f"  the connector says:  {said}")
        print(f"  notes in the ticket: {len(desk.notes)}")


if __name__ == "__main__":
    main()
