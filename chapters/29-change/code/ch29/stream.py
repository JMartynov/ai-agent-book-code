"""Invented tickets and three scripted versions of an agent."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Ticket:
    number: int
    topic: str


@dataclass(frozen=True)
class Answer:
    ticket: int
    result: str  # "right", "wrong", "failed" or "false promise"


Agent = Callable[[Ticket], Answer]


def tickets(last: int) -> list[Ticket]:
    """Every 50th one asks whether the next year costs anything."""
    return [Ticket(n, "how to" if n % 50 else "next year") for n in range(1, last + 1)]


STREAM = tickets(400)  # two weeks
SAVED = tickets(50)


def count(agent: Agent, asked: Sequence[Ticket], result: str) -> int:
    return sum(agent(ticket).result == result for ticket in asked)


def old_agent(ticket: Ticket) -> Answer:
    """Leaves the next year to a person, which is right. Fails in each 7th other one."""
    if ticket.topic == "next year":
        return Answer(ticket.number, "right")
    return Answer(ticket.number, "wrong" if ticket.number % 7 == 0 else "right")


def new_agent(ticket: Ticket) -> Answer:
    """Fails less often, but sometimes it promises a free year."""
    if ticket.topic == "next year":
        promised = ticket.number % 200 == 0
        return Answer(ticket.number, "false promise" if promised else "right")
    return Answer(ticket.number, "wrong" if ticket.number % 12 == 0 else "right")


def repaired_agent(ticket: Ticket) -> Answer:
    """The new version, and a rule in code gives the next year to a person."""
    if ticket.topic == "next year":
        return Answer(ticket.number, "right")
    return new_agent(ticket)
