"""The new version answers beside the old one, and nobody hears it."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .stream import Agent, Answer, Ticket


@dataclass
class Desk:
    sent: list[Answer] = field(default_factory=list)


# region: silent
@dataclass
class Runner:
    agent: Agent
    ledger: set[int]  # tickets that it has already taken

    def handle(self, ticket: Ticket) -> Answer | None:
        if ticket.number in self.ledger:
            return None
        self.ledger.add(ticket.number)
        return self.agent(ticket)


def silent_run(
    tickets: Sequence[Ticket], old: Runner, new: Runner, desk: Desk
) -> list[Answer]:
    unheard = []
    for ticket in tickets:
        answer = old.handle(ticket)  # the customer comes first
        if answer is not None:
            desk.sent.append(answer)
        try:
            answer = new.handle(ticket)
        except Exception:  # the silent version may fail, and nobody waits for it
            answer = Answer(ticket.number, "failed")
        if answer is not None:
            unheard.append(answer)
    return unheard


# endregion: silent
