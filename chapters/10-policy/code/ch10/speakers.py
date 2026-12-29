"""One rule, a narrower one, and two people who speak: ``python -m ch10.speakers``."""

from __future__ import annotations

from ch10.policy import decide
from ch10.subjects import risky_subjects, risky_subjects_narrow
from ch10.tickets import CHANGE, SUPPORT


def main() -> None:
    for speaker, text in [("A customer writes", CHANGE), ("Our draft says", SUPPORT)]:
        print(f"{speaker}: {text}")
        print(f"  the rule:       {decide(risky_subjects(text))[0]}")
        print(f"  a narrower one: {decide(risky_subjects_narrow(text))[0]}")


if __name__ == "__main__":
    main()
