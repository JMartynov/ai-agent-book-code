"""The first version, before and after an update: ``python -m ch08.before``."""

from __future__ import annotations

from ch08.loose_prompt import build_without_forbidden
from ch08.tickets import TICKET, after_update


def main() -> None:
    print("The model reads, before the update:")
    print(build_without_forbidden(TICKET))
    print("\nThe model reads, after the update:")
    print(build_without_forbidden(after_update(TICKET)))


if __name__ == "__main__":
    main()
