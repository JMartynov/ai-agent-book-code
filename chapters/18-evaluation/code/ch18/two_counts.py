"""The same percentage, and two different judges: ``python -m ch18.two_counts``."""

from __future__ import annotations

from ch18.agreement import agreement, bad_found, good_refused
from ch18.cases import before_the_change
from ch18.judges import first_judge, repaired_judge


def main() -> None:
    cases = before_the_change()
    print("                agrees   bad found   good refused")
    for name, judge in (
        ("first judge", first_judge),
        ("repaired judge", repaired_judge),
    ):
        found, bad = bad_found(cases, judge)
        refused, good = good_refused(cases, judge)
        percent = f"{agreement(cases, judge):.0%}"
        print(f"{name:<14}  {percent}      {found} of {bad}      {refused} of {good}")


if __name__ == "__main__":
    main()
