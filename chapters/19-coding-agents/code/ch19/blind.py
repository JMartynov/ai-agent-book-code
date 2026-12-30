"""Wrong work that the second gate accepts: ``python -m ch19.blind``."""

from __future__ import annotations

from ch19.agent import REPORT, shortcut
from ch19.files import BEFORE, result
from ch19.gates import second_gate
from ch19.task import HOURS, read


def main() -> None:
    after = shortcut()
    findings = second_gate(HOURS, read(REPORT), BEFORE, after)
    print(f"the gate finds:   {', '.join(findings) or 'nothing'}")
    print(f"two days are:     {result(after, 'hours(2)')} hours")
    print(f"three days are:   {result(after, 'hours(3)')} hours")


if __name__ == "__main__":
    main()
