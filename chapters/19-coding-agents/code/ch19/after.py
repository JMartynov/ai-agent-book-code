"""The same work with the second gate, and a second try: ``python -m ch19.after``."""

from __future__ import annotations

from ch19.agent import REPORT, first_try, second_try
from ch19.files import BEFORE, Files, result
from ch19.gates import second_gate
from ch19.task import HOURS, read


def show(title: str, after: Files) -> None:
    print(title)
    findings = second_gate(HOURS, read(REPORT), BEFORE, after)
    for finding in findings or ["the gate finds nothing"]:
        print(f"  {finding}")
    for days in (2, 3):
        print(f"  {days} days are {result(after, f'hours({days})')} hours")


def main() -> None:
    show("the work from last week", first_try())
    show("a new try, with the written task", second_try())


if __name__ == "__main__":
    main()
