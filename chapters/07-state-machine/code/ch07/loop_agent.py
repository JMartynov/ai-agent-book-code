"""The first version: the model chooses each step, and a counter ends the loop."""

from __future__ import annotations

from collections.abc import Callable

from ch07.model import Model
from ch07.policy import may_write


# region: handle
def handle(
    ticket: str,
    model: Model,
    search: Callable[[str], str],
    notes: list[str],
    limit: int = 5,
) -> None:
    known: list[str] = []
    for _ in range(limit):
        wish = model.next_wish(known)
        if wish.kind == "search":
            known.append(search(wish.text))
        elif wish.kind == "check":
            known.append("allowed" if may_write(ticket) else "a person must decide")
        else:
            notes.append(wish.text)
            return


# endregion: handle
