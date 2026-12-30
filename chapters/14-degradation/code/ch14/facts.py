"""What code knows about a ticket without any model."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

NOW = datetime(2026, 5, 8, 12, 0)  # a Friday
ARTICLES = {"login": "Reset your password", "export": "Export large tables"}


class BadTicket(Exception):
    """The data of this one ticket cannot be read."""


@dataclass(frozen=True)
class Ticket:
    id: str
    opened: str
    text: str


TICKETS = [
    Ticket("T1", "2026-05-08 11:00", "My login fails."),
    Ticket("T2", "yesterday", "The export stops halfway."),
    Ticket("T3", "2026-05-08 09:00", "The export is empty."),
    Ticket("T4", "2026-05-08 08:00", "Another login problem."),
    Ticket("T5", "2026-05-07 12:00", "No login since yesterday."),
    Ticket("T6", "2026-05-08 07:00", "The export is slow."),
]


# region: facts
def facts(ticket: Ticket) -> str:
    try:
        waiting = NOW - datetime.fromisoformat(ticket.opened)
    except (ValueError, TypeError) as error:
        raise BadTicket(ticket.id) from error
    found = [title for word, title in ARTICLES.items() if word in ticket.text]
    article = found[0] if found else "none"
    hours = int(waiting.total_seconds() // 3600)
    return f"waiting {hours} h, article: {article}"


# endregion: facts
