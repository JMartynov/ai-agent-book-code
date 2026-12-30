"""Friday in the pipeline, and Monday on your computer: ``python -m ch22.before``."""

from __future__ import annotations

from ch22.gate import first
from ch22.suite import COMPLETE, PIPELINE, run


def main() -> None:
    friday = run(PIPELINE)
    states = [result.state for result in friday]
    print("Friday, in the pipeline")
    print(f"  {states.count('passed')} passed, {states.count('skipped')} skipped")
    print(f"  {first(friday)}")
    print("Monday, on your computer, where the connector is installed")
    print(f"  {first(run(COMPLETE))}")


if __name__ == "__main__":
    main()
