"""All runs of the chapter: ``python -m ch05.demo``."""

from __future__ import annotations

from ch05 import after, before, first_run


def main() -> None:
    print("Kim's first connector")
    before.main()
    print("\nThe shared checks")
    first_run.main()
    print("\nThe repaired connector")
    after.main()


if __name__ == "__main__":
    main()
