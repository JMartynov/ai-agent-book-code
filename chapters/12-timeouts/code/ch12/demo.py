"""All runs of the chapter: ``python -m ch12.demo``."""

from __future__ import annotations

from ch12 import after, before, late


def main() -> None:
    print("SEND AGAIN")
    before.main()
    print("\nLOOK, AND SEND AGAIN IF NOTHING IS FOUND")
    late.main()
    print("\nTHREE VERSIONS")
    after.main()


if __name__ == "__main__":
    main()
