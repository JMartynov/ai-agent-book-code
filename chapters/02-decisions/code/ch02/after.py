"""Kim's change meets the check for decision D-003: ``python -m ch02.after``."""

from __future__ import annotations

from textwrap import indent

from ch02 import notes_only
from ch02.kims_change import KimsDesk
from ch02.records import read_records


def main() -> None:
    decision = next(r for r in read_records() if r.id == "D-003")
    print("The check for D-003 refuses Kim's change:")
    for refusal in notes_only.refusals(KimsDesk, decision):
        print(indent(refusal, "  "))


if __name__ == "__main__":
    main()
