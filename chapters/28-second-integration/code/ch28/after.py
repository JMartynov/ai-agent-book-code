"""The same note, and each connector has answered: ``python -m ch28.after``."""

from __future__ import annotations

from .checks import CHECKS, verdict
from .core import write_note
from .desks import AlphaDesk, DeltaDesk, GammaDesk
from .texts import DRAFT, allow_all_signs, show


def main() -> None:
    allow_all_signs()
    for name, new_desk in (
        ("Alpha", AlphaDesk),
        ("Gamma", GammaDesk),
        ("Delta", DeltaDesk),
    ):
        desk = new_desk()
        print(f"{name}, shared checks: {verdict(new_desk, CHECKS)}")
        show(f"  the core says: {write_note(desk, DRAFT)}", desk.note())


if __name__ == "__main__":
    main()
