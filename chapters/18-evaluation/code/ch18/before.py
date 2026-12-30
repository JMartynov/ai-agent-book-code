"""A judge that agrees with Mara, and a change: ``python -m ch18.before``."""

from __future__ import annotations

from ch18.agreement import agreement
from ch18.cases import after_the_change, before_the_change
from ch18.judges import first_judge


def main() -> None:
    cases = before_the_change()
    print("fifty answers before the change")
    print(f"  Mara says good:       {sum(case.good for case in cases)}")
    says_good = sum(first_judge(case.ticket, case.answer) for case in cases)
    print(f"  the judge says good:  {says_good}")
    print(f"  they agree in:        {agreement(cases, first_judge):.0%}")
    cases = after_the_change()
    print("fifty answers after the change")
    says_good = sum(first_judge(case.ticket, case.answer) for case in cases)
    print(f"  the judge says good:  {says_good}")


if __name__ == "__main__":
    main()
