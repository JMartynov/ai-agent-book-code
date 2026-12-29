"""The same work, the question that could stop us first: ``python -m ch03.after``."""

from __future__ import annotations

from ch03 import by_risk
from ch03.before import show_until_the_no
from ch03.tasks import TASKS


def main() -> None:
    show_until_the_no(by_risk.order(TASKS))


if __name__ == "__main__":
    main()
