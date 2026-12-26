"""Invented tickets and two scripted versions of an agent."""

from __future__ import annotations

from collections.abc import Callable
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

# 400 tickets of some weeks. Every 50th one asks for a refund.
STREAM = [Ticket(n, "how to" if n % 50 else "refund") for n in range(1, 401)]
# The test set was written before anybody asked for a refund.
TEST_SET = [Ticket(n, "how to") for n in range(1, 51)]


def old_agent(ticket: Ticket) -> Answer:
    """Gives refunds to a person, which is right. Fails in each 7th other ticket."""
    if ticket.topic == "refund":
        return Answer(ticket.number, "right")
    return Answer(ticket.number, "wrong" if ticket.number % 7 == 0 else "right")


def new_agent(ticket: Ticket) -> Answer:
    """Fails less often, but sometimes it promises money."""
    if ticket.topic == "refund":
        promised = ticket.number % 200 == 0
        return Answer(ticket.number, "false promise" if promised else "right")
    return Answer(ticket.number, "wrong" if ticket.number % 12 == 0 else "right")
