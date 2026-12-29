"""The first set of tools and one ticket: ``python -m ch06.before``."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from textwrap import indent

from ch06 import loose_tools
from ch06.catalogue import described
from ch06.model import CONNECTION, work


def show(steps: list[list[str]]) -> None:
    for asked, answer in steps:
        print(f"  {asked}")
        print(indent(answer, "      "))


def show_ticket(tools: Mapping[str, Callable[..., str]]) -> None:
    print("The model reads:")
    print(f"  Ticket of {CONNECTION.customer}: {CONNECTION.text}")
    for line in described(tools):
        print(f"  {line}")
    print("The model calls:")
    show(work(tools, CONNECTION))


def main() -> None:
    show_ticket(loose_tools.TOOLS)


if __name__ == "__main__":
    main()
