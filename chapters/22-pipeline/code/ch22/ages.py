"""The last result of a slow check, and its age: ``python -m ch22.ages``.

The ages are written by hand. A pipeline calculates them from the last run.
"""

from __future__ import annotations

from dataclasses import dataclass


# region: last
@dataclass(frozen=True)
class Last:
    name: str
    verdict: str
    days: int
    changes: int  # merged since this run


def line(last: Last, most_days: int) -> str:
    age = f"{last.days} days and {last.changes} changes ago"
    if last.days > most_days:
        return f"{last.name}: not checked, last {last.verdict} {age}"
    return f"{last.name}: {last.verdict} {age}"


# endregion: last

HELPDESK = Last("real helpdesk", "green", days=2, changes=9)
MODEL = Last("real model", "green", days=23, changes=71)


def show() -> None:
    print(f"  {line(HELPDESK, most_days=3)}")
    print(f"  {line(MODEL, most_days=14)}")


def main() -> None:
    print("next to each change")
    show()


if __name__ == "__main__":
    main()
