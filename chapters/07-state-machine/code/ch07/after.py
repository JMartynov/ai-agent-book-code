"""The second program and four tickets: ``python -m ch07.after``."""

from __future__ import annotations

from collections.abc import Callable

from ch07.model import CalmModel, HastyModel, Model, RephrasingModel
from ch07.runner import run
from ch07.tickets import FORGOTTEN, IMPORT, REFUND, broken_search, working_search


def scene(ticket: str, model: Model, search: Callable[[str], str]) -> None:
    notes: list[str] = []
    people: list[str] = []
    record = run(ticket, model, search, notes, people)
    print(ticket)
    print(f"  path:          {' > '.join(record.path)}")
    print(f"  internal note: {notes[0] if notes else 'none'}")
    print(f"  for a person:  {record.reason if people else 'nothing'}")


def main() -> None:
    scene(FORGOTTEN, CalmModel(), working_search)
    scene(REFUND, HastyModel(), working_search)
    scene(IMPORT, RephrasingModel(), working_search)
    print("\nThe search is down:")
    scene(FORGOTTEN, CalmModel(), broken_search)


if __name__ == "__main__":
    main()
