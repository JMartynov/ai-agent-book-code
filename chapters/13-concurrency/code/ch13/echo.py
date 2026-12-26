"""Is the newest change only our own note?"""

from __future__ import annotations

from ch13.desk import AGENT, Ticket


# region: echo
def only_own_note(ticket: Ticket) -> bool:
    last = ticket.messages[-1]
    before = len(ticket.messages) - 1
    return last.author == AGENT and last.answers == before


# endregion: echo
