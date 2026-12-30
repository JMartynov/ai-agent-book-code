"""Changes that touch the list of their own gate: ``python -m ch22.guard``."""

from __future__ import annotations

from ch22.gate import third
from ch22.missing import WITHOUT
from ch22.program import is_ours_repaired
from ch22.rules import RULES, Rules, judge, weaker
from ch22.suite import COMPLETE, TESTS, Setup, first_line, run

SHORTER = Rules(
    expected=tuple(name for name in RULES.expected if name != "one note"),
    may_skip=RULES.may_skip,
)
LONGER = Rules(expected=(*RULES.expected, "new test"), may_skip=RULES.may_skip)
REPAIRED = Setup(COMPLETE.installed, ours=is_ours_repaired)


def main() -> None:
    removed = run(COMPLETE, WITHOUT)
    print("a change removes the test, and its line in the list")
    print(f"  with the list of the change  {third(removed, SHORTER)}")
    print(f"  with both lists              {third(removed, judge(RULES, SHORTER))}")
    print(f"  for a second person          {', '.join(weaker(RULES, SHORTER))}")
    added = run(REPAIRED, {**TESTS, "new test": first_line})
    print("a change adds a test, and its line")
    print(f"  with both lists              {third(added, judge(RULES, LONGER))}")


if __name__ == "__main__":
    main()
