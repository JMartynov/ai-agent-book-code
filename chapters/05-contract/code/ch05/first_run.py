"""The shared checks meet two connectors: ``python -m ch05.first_run``."""

from __future__ import annotations

from ch05 import setups
from ch05.suite import Setup, accepted, run


def show_checks(name: str, setup: Setup) -> None:
    results = run(setup)
    print(f"{name}: {'accepted' if accepted(results) else 'REFUSED'}")
    for check, result in results.items():
        if result != "kept":
            print(f"  {check.replace('_', ' ')}:")
            print(f"    {result}")


def main() -> None:
    show_checks("Alpha", setups.alpha)
    show_checks("Gamma", setups.first_gamma)


if __name__ == "__main__":
    main()
