"""Ten invented tasks for an agent that writes drafts for a helpdesk."""

from __future__ import annotations

from dataclasses import dataclass


# region: task
@dataclass(frozen=True)
class Task:
    id: str
    title: str
    days: int
    needs: tuple[str, ...] = ()
    could_stop_us: str = ""  # the question that this task answers


# endregion: task


NOTES = "Can we write where no customer sees it?"
USERS = "Does anybody use the drafts?"

# region: list
TASKS = [
    Task("T01", "Empty project that runs", 1),
    Task("T02", "Colours for the notes", 1, ("T01",)),
    Task("T03", "Read a ticket", 2, ("T01",)),
    Task("T04", "Internal note in the new helpdesk", 4, ("T03",), NOTES),
    Task("T05", "Draft an answer", 3, ("T03", "T09")),
    Task("T06", "Connection to the first helpdesk", 5, ("T03",)),
    Task("T07", "Weekly report", 1, ("T03",)),
    Task("T08", "Page for settings", 2, ("T01",)),
    Task("T09", "Search the articles", 2, ("T01",)),
    Task("T10", "Trial with five colleagues", 3, ("T04", "T05", "T06"), USERS),
]
# endregion: list


def without_need(tasks: list[Task], task: str, need: str) -> list[Task]:
    """The same tasks after somebody asked: what exactly do we need from it?"""
    return [
        Task(
            t.id,
            t.title,
            t.days,
            tuple(n for n in t.needs if (t.id, n) != (task, need)),
            t.could_stop_us,
        )
        for t in tasks
    ]
