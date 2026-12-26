"""First version: read, think, write."""

from __future__ import annotations

from ch13.desk import AGENT, Message, Ticket, think


# region: run
def answer(ticket: Ticket) -> str:
    seen = list(ticket.messages)
    note = think(seen)
    ticket.meanwhile("think")
    ticket.add(Message(AGENT, note))
    return "done"


# endregion: run
