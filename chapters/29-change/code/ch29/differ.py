"""Two versions and the same tickets: ``python -m ch29.differ``."""

from __future__ import annotations

from .chance import by_chance, only_one_right
from .stream import SAVED, STREAM, new_agent, old_agent


def main() -> None:
    print("only one version is right   old   new   by chance")
    for name, asked in (("50 saved tickets", SAVED), ("400 real ones", STREAM)):
        old, new = only_one_right(
            [old_agent(ticket) for ticket in asked],
            [new_agent(ticket) for ticket in asked],
        )
        print(f"  {name:<24}{old:>5}{new:>6}{by_chance(old, new):>12.0%}")


if __name__ == "__main__":
    main()
