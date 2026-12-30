"""The wrong first way: compare two averages and replace the agent."""

from __future__ import annotations

from collections.abc import Sequence

from .stream import Agent, Ticket, count


# region: replace
def choose(old: Agent, new: Agent, saved: Sequence[Ticket]) -> Agent:
    better = count(new, saved, "right") > count(old, saved, "right")
    return new if better else old


# endregion: replace
