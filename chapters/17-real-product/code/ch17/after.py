"""The same note again, with an emulator that has learned: ``python -m ch17.after``."""

from __future__ import annotations

from ch17.before import NOTE
from ch17.connector import add_note_v1, add_note_v2
from ch17.desks import Product, TaughtEmulator


def main() -> None:
    runs = (
        ("first connector, the taught emulator", add_note_v1, TaughtEmulator()),
        ("repaired connector, the taught emulator", add_note_v2, TaughtEmulator()),
        ("repaired connector, the real helpdesk", add_note_v2, Product()),
    )
    for name, add_note, desk in runs:
        said = add_note(desk, "m1", NOTE)
        print(name)
        print(f"  the connector says:  {said}")
        print(f"  notes in the ticket: {len(desk.notes)}")


if __name__ == "__main__":
    main()
