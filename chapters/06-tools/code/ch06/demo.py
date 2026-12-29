"""All runs of the chapter: ``python -m ch06.demo``."""

from __future__ import annotations

from ch06 import after, before, errors


def main() -> None:
    print("FIRST SET OF TOOLS")
    before.main()
    print("\nTWO ERROR MESSAGES")
    errors.main()
    print("\nSECOND SET OF TOOLS")
    after.main()


if __name__ == "__main__":
    main()
