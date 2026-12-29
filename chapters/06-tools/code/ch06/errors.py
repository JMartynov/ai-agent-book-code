"""The same wrong topic, two error messages: ``python -m ch06.errors``."""

from __future__ import annotations

from ch06 import loose_tools
from ch06.before import show
from ch06.model import PROXY, work
from ch06.strict_tools import Session, tools_for


def main() -> None:
    print(f"Ticket of {PROXY.customer}: {PROXY.text}")
    print("The first write_note:")
    show(work(loose_tools.TOOLS, PROXY)[1:])
    print("The new write_note:")
    show(work(tools_for(Session(PROXY.customer)), PROXY)[1:])


if __name__ == "__main__":
    main()
