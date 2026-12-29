"""All runs of the chapter: ``python -m ch13.demo``."""

from __future__ import annotations

from ch13 import after, before, gap, loop, stale


def main() -> None:
    print("READ, THINK, WRITE")
    before.main()
    print("\nCOMPARE BEFORE WRITING")
    stale.main()
    print("\nTHE GAP THAT STAYS")
    gap.main()
    print("\nTHE AGENT ANSWERS ITSELF")
    loop.main()
    print("\nTHE FINISHED AGENT")
    after.main()


if __name__ == "__main__":
    main()
