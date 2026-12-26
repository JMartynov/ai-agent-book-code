"""Second version: write only if the ticket is still the one that was read."""

from __future__ import annotations

from ch13.desk import AGENT, Message, Ticket, think


# region: run
def answer(ticket: Ticket) -> str:
    version, seen = ticket.version, list(ticket.messages)
    note = think(seen)
    ticket.meanwhile("think")
    if ticket.version != version:
        return "stale"
    ticket.meanwhile("gap")
    ticket.add(Message(AGENT, note, answers=version))
    return "done"


# endregion: run
