"""The wrong first way: compare two averages and replace the agent."""

from __future__ import annotations

from collections.abc import Sequence

from .stream import Agent, Ticket


# region: replace
def count(agent: Agent, tickets: Sequence[Ticket], result: str) -> int:
    return sum(agent(ticket).result == result for ticket in tickets)


def choose(old: Agent, new: Agent, test_set: Sequence[Ticket]) -> Agent:
    better = count(new, test_set, "right") > count(old, test_set, "right")
    return new if better else old


# endregion: replace
