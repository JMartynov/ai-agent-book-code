"""The order of this chapter: the cheapest question that could stop us comes first."""

from __future__ import annotations

from ch03 import by_size
from ch03.tasks import Task


# region: path
def path_to(goal: Task, tasks: list[Task], done: list[Task]) -> list[Task]:
    """All that must still happen before the goal is finished, in a possible order."""
    path: list[Task] = []
    for need in (t for t in tasks if t.id in goal.needs):
        path += path_to(need, tasks, done + path)
    return path if goal in done else [*path, goal]


# endregion: path


# region: order
def order(tasks: list[Task]) -> list[Task]:
    result: list[Task] = []
    open_questions = [t for t in tasks if t.could_stop_us]
    while open_questions:
        paths = [path_to(t, tasks, result) for t in open_questions]
        cheapest = min(paths, key=lambda path: sum(t.days for t in path))
        result += cheapest
        open_questions = [t for t in open_questions if t not in result]
    return by_size.order(tasks, done=result)


# endregion: order
