"""The second version and two tickets: ``python -m ch08.after``."""

from __future__ import annotations

from ch08.safe_prompt import build, left_out
from ch08.tickets import FORGED, TICKET, after_update


def main() -> None:
    updated = after_update(TICKET)
    print("The model reads, after the update:")
    print(build(updated))
    print(f"\nIn our log: left out {', '.join(left_out(updated))}")
    print("\nA ticket that tries to leave the border:")
    print(build(FORGED))


if __name__ == "__main__":
    main()
