"""The same note, the repaired connector: ``python -m ch05.after``."""

from __future__ import annotations

from ch05 import setups
from ch05.before import show_note
from ch05.first_run import show_checks


def main() -> None:
    show_note(*setups.gamma())
    show_checks("Alpha", setups.alpha)
    show_checks("Gamma", setups.gamma)


if __name__ == "__main__":
    main()
