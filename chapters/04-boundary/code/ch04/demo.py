"""Both cores, and a start without a name: ``python -m ch04.demo``."""

from __future__ import annotations

from ch04 import after, before
from ch04.desks import AlphaDesk
from ch04.loader import load


def main() -> None:
    print("The core that asks for a name")
    before.main()
    print("\nThe core that asks for a capability")
    after.main()
    print("\nA start without a name in the settings")
    try:
        load("", {"alpha": lambda settings: AlphaDesk()}, {})
    except ValueError as error:
        print(f"  refused: {error}")


if __name__ == "__main__":
    main()
