"""The same two drafts, and the rule may ask: ``python -m ch26.after``."""

from __future__ import annotations

from .ask import marked, release
from .rules import Finding
from .sentences import MONDAY, THURSDAY


def colleague(draft: str, passage: Finding) -> bool:
    """A script that reads. A real colleague can be tired."""
    return "not free of charge" in draft


def main() -> None:
    for day, draft in (("Monday", MONDAY), ("Thursday", THURSDAY)):
        print(day)
        for line in marked(draft):
            print(f"  {line}")
        print(f"  -> {release(draft, colleague)}")


if __name__ == "__main__":
    main()
