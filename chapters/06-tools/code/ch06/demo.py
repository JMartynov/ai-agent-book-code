"""One ticket, one scripted model, two sets of tools: ``python -m ch06.demo``."""

from __future__ import annotations

from textwrap import indent

from ch06 import loose_tools
from ch06.model import TICKET, work
from ch06.strict_tools import Session, tools_for


def show(title: str, steps: list[tuple[str, str]]) -> None:
    print(f"\n{title}")
    for asked, answer in steps:
        print(f"  {asked}")
        print(indent(answer, "      "))


def main() -> None:
    print(f"A ticket of the customer Birch: {TICKET}")
    show("First set of tools", work(loose_tools.TOOLS))
    show("Second set of tools", work(tools_for(Session("Birch"))))


if __name__ == "__main__":
    main()
