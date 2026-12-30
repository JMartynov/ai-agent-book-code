"""The same note in two helpdesks: ``python -m ch28.before``."""

from __future__ import annotations

from .checks import FIRST_CHECKS, verdict
from .core import first_write_note
from .desks import FirstAlphaDesk, FirstDeltaDesk
from .texts import DRAFT, allow_all_signs, show


def main() -> None:
    allow_all_signs()
    for name, new_desk in (("Alpha", FirstAlphaDesk), ("Delta", FirstDeltaDesk)):
        desk = new_desk()
        print(f"{name}, shared checks: {verdict(new_desk, FIRST_CHECKS)}")
        show(f"  the core says: {first_write_note(desk, DRAFT)}", desk.note())


if __name__ == "__main__":
    main()
