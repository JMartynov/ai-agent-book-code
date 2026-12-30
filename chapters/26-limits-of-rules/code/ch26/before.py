"""One rule, one exception and two drafts: ``python -m ch26.before``."""

from __future__ import annotations

from .rules import first_rule, two_answers
from .sentences import MONDAY, THURSDAY


def main() -> None:
    for day, draft in (("Monday", MONDAY), ("Thursday", THURSDAY)):
        print(day)
        print(f"  {draft}")
        print(f"  the rule alone:     {first_rule(draft)}")
        print(f"  with the exception: {two_answers(draft)}")


if __name__ == "__main__":
    main()
