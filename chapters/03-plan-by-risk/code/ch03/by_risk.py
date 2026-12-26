"""The order of this chapter: the cheapest question that could stop us comes first."""

from __future__ import annotations

from ch03 import by_size
from ch03.tickets import Ticket


# region: path
def path_to(goal: Ticket, tickets: list[Ticket], done: list[Ticket]) -> list[Ticket]:
    """All that must still happen before the goal is finished, in a possible order."""
    path: list[Ticket] = []
    for need in (t for t in tickets if t.id in goal.needs):
        path += path_to(need, tickets, done + path)
    return path if goal in done else [*path, goal]


# endregion: path


# region: order
def order(tickets: list[Ticket]) -> list[Ticket]:
    result: list[Ticket] = []
    open_questions = [t for t in tickets if t.could_stop_us]
    while open_questions:
        paths = [path_to(t, tickets, result) for t in open_questions]
        cheapest = min(paths, key=lambda path: sum(t.days for t in path))
        result += cheapest
        open_questions = [t for t in open_questions if t not in result]
    return by_size.order(tickets, done=result)


# endregion: order
