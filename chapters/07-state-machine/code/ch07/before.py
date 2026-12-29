"""The first program and two tickets: ``python -m ch07.before``."""

from __future__ import annotations

from ch07.loop_agent import handle
from ch07.model import CalmModel, HastyModel, Model, Wish
from ch07.tickets import FORGOTTEN, REFUND, working_search


class Shown:
    """Prints each wish of a model."""

    def __init__(self, model: Model) -> None:
        self._model = model

    def next_wish(self, known: list[str]) -> Wish:
        wish = self._model.next_wish(known)
        print(f"  the model: {wish.kind}({wish.text!r})")
        return wish


def scene(ticket: str, model: Model) -> None:
    notes: list[str] = []
    print(ticket)
    handle(ticket, Shown(model), working_search, notes)
    print(f"  internal note: {notes[0] if notes else 'none'}")


def main() -> None:
    scene(FORGOTTEN, CalmModel())
    scene(REFUND, HastyModel())


if __name__ == "__main__":
    main()
