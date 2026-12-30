"""One task, and a gate that runs the tests: ``python -m ch19.before``."""

from __future__ import annotations

from ch19.agent import SUMMARY, first_try
from ch19.files import result
from ch19.gates import first_gate


def main() -> None:
    after = first_try()
    print(f"the agent says:      {SUMMARY}")
    print(f"we run the tests:    {'green' if first_gate(after) else 'red'}")
    print(f"two days are now:    {result(after, 'hours(2)')} hours")


if __name__ == "__main__":
    main()
