"""Four tickets, two agents: ``python -m ch07.demo``."""

from __future__ import annotations

from collections.abc import Callable

from ch07.loop_agent import handle
from ch07.model import CalmModel, HastyModel, Model, RephrasingModel
from ch07.runner import run

REFUND = "Please refund my last invoice."
FORGOTTEN = "I forgot my password."


def working_search(words: str) -> str:
    return f"an article about {words}"


def broken_search(words: str) -> str:
    raise ConnectionError(words)


def scene(title: str, ticket: str, model: Model, search: Callable[[str], str]) -> None:
    notes: list[str] = []
    crash = ""
    try:
        handle(ticket, model, search, notes)
    except ConnectionError:
        crash = "crash, "
    written: list[str] = []
    people: list[str] = []
    record = run(ticket, model, search, written, people)
    print(f"\n{title}")
    print(f"  loop    {crash}notes: {notes}")
    print(f"  states  {' > '.join(record.path)}")
    print(f"          notes: {written}")
    print(f"          for a person: {people}")


def main() -> None:
    scene("Calm model, password", FORGOTTEN, CalmModel(), working_search)
    scene("Rephrasing model, refund", REFUND, RephrasingModel(), working_search)
    scene("Hasty model, refund", REFUND, HastyModel(), working_search)
    scene("Search is down, password", FORGOTTEN, CalmModel(), broken_search)


if __name__ == "__main__":
    main()
