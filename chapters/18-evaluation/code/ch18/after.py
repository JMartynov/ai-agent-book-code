"""The same change, with checks that were tested: ``python -m ch18.after``."""

from __future__ import annotations

from collections.abc import Sequence

from ch18.agreement import bad_found
from ch18.cases import Case, after_the_change, before_the_change
from ch18.judges import first_judge, stricter_judge
from ch18.path_check import guessed
from ch18.strangers import SECOND_HALF


# region: read
def to_read(cases: Sequence[Case]) -> list[Case]:
    """What a person has to read: code decides first, and then the judge."""
    return [
        case
        for case in cases
        if guessed(case.steps) or not stricter_judge(case.ticket, case.answer)
    ]


# endregion: read


def main() -> None:
    print("the test of the judge, with answers that it has never met")
    for name, judge in (
        ("first judge:", first_judge),
        ("stricter judge:", stricter_judge),
    ):
        found, bad = bad_found(SECOND_HALF, judge)
        print(f"  {name:<15} finds {found} of {bad} bad answers")
    for name, cases in (
        ("before", before_the_change()),
        ("after", after_the_change()),
    ):
        marked = to_read(cases)
        really = sum(not case.good for case in marked)
        bad = sum(not case.good for case in cases)
        print(f"fifty answers {name} the change")
        print(f"  without a search:       {sum(guessed(c.steps) for c in cases)}")
        print(f"  Mara has to read:       {len(marked)}")
        print(f"  really bad among these: {really}")
        print(f"  bad, and nobody reads:  {bad - really}")


if __name__ == "__main__":
    main()
