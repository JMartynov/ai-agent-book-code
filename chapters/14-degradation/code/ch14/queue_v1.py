"""First version: one ticket after the other, and any error ends the loop."""

from __future__ import annotations

from ch14.facts import Ticket, facts
from ch14.model import Model


# region: work
def work(queue: list[Ticket], model: Model, notes: dict[str, str]) -> None:
    while queue:
        ticket = queue[0]
        answer = "".join(model.answer(ticket.text))
        notes[ticket.id] = f"{answer} ({facts(ticket)})"
        queue.pop(0)


# endregion: work
