"""The second set of tools and the same ticket: ``python -m ch06.after``."""

from __future__ import annotations

from ch06.before import show_ticket
from ch06.model import CONNECTION
from ch06.strict_tools import Session, tools_for


def main() -> None:
    show_ticket(tools_for(Session(CONNECTION.customer)))


if __name__ == "__main__":
    main()
