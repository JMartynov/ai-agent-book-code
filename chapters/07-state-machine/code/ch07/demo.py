"""All runs of the chapter: ``python -m ch07.demo``."""

from __future__ import annotations

from ch07 import after, before, stuck


def main() -> None:
    print("THE MODEL CHOOSES THE NEXT STEP")
    before.main()
    stuck.main()
    print("\nCODE CHOOSES THE NEXT STEP")
    after.main()


if __name__ == "__main__":
    main()
