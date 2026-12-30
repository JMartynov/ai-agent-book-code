"""The same Friday with the third gate: ``python -m ch22.after``."""

from __future__ import annotations

from ch22.ages import show
from ch22.gate import third
from ch22.guard import REPAIRED
from ch22.rules import RULES
from ch22.suite import COMPLETE, run


def main() -> None:
    print("Friday, the new first line")
    print(f"  quick tests: {third(run(COMPLETE), RULES)}")
    print("Friday, the connector takes the line from the core")
    results = run(REPAIRED)
    skipped = [f"{r.name} ({r.reason})" for r in results if r.state == "skipped"]
    print(f"  quick tests: {third(results, RULES)}")
    print(f"  not run, with a reason: {', '.join(skipped)}")
    show()


if __name__ == "__main__":
    main()
