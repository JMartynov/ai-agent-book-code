"""A test that has disappeared leaves no result: ``python -m ch22.missing``."""

from __future__ import annotations

from ch22.gate import second, third
from ch22.rules import RULES
from ch22.suite import COMPLETE, TESTS, run

WITHOUT = {name: test for name, test in TESTS.items() if name != "one note"}


def main() -> None:
    results = run(COMPLETE, WITHOUT)
    print("somebody has moved the test 'one note' away")
    print(f"  without a list  {second(results, RULES.may_skip)}")
    print(f"  with the list   {third(results, RULES)}")


if __name__ == "__main__":
    main()
