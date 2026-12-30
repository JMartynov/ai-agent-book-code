"""The new code with two sets of tests: ``python -m ch19.old_tests``."""

from __future__ import annotations

from ch19.agent import first_try
from ch19.files import BEFORE, green
from ch19.gates import old_tests_pass


def colour(passed: bool) -> str:
    return "green" if passed else "red"


def main() -> None:
    after = first_try()
    print("the new code")
    print(f"  with the tests that the agent left: {colour(green(after))}")
    print(
        f"  with the tests from before:         {colour(old_tests_pass(BEFORE, after))}"
    )


if __name__ == "__main__":
    main()
