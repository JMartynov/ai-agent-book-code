"""The same Friday, and a gate that asks for reasons: ``python -m ch22.reasons``."""

from __future__ import annotations

from ch22.gate import second
from ch22.rules import RULES
from ch22.suite import COMPLETE, PIPELINE, run


def main() -> None:
    print("the pipeline has only the core")
    print(f"  {second(run(PIPELINE), RULES.may_skip)}")
    print("the pipeline has the connector, too")
    print(f"  {second(run(COMPLETE), RULES.may_skip)}")


if __name__ == "__main__":
    main()
