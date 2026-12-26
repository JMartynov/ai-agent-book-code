"""Ten invented tickets for an agent that writes drafts for a helpdesk."""

from __future__ import annotations

from dataclasses import dataclass


# region: ticket
@dataclass(frozen=True)
class Ticket:
    id: str
    title: str
    days: int
    needs: tuple[str, ...] = ()
    could_stop_us: str = ""  # the question that this ticket answers


# endregion: ticket


NOTES = "Can we write where no customer sees it?"
USERS = "Does anybody use the drafts?"

# region: list
TICKETS = [
    Ticket("T01", "Empty project that runs", 1),
    Ticket("T02", "Colours for the notes", 1, ("T01",)),
    Ticket("T03", "Read a support ticket", 2, ("T01",)),
    Ticket("T04", "Internal note in the real helpdesk", 4, ("T03",), NOTES),
    Ticket("T05", "Draft an answer", 3, ("T03", "T09")),
    Ticket("T06", "Second helpdesk", 5, ("T03",)),
    Ticket("T07", "Weekly report", 1, ("T03",)),
    Ticket("T08", "Page for settings", 2, ("T01",)),
    Ticket("T09", "Search the articles", 2, ("T01",)),
    Ticket("T10", "Trial with five people", 3, ("T04", "T05", "T06"), USERS),
]
# endregion: list


def without_need(tickets: list[Ticket], ticket: str, need: str) -> list[Ticket]:
    """The same tickets after somebody asked: what exactly do we need from it?"""
    return [
        Ticket(
            t.id,
            t.title,
            t.days,
            tuple(n for n in t.needs if (t.id, n) != (ticket, need)),
            t.could_stop_us,
        )
        for t in tickets
    ]
