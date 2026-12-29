"""The first version: send every field, except those that we know to be private."""

from __future__ import annotations

from ch08.tickets import Ticket

# region: loose
FORBIDDEN = {"address", "phone", "agent_rating"}


def build_all(ticket: Ticket) -> str:
    return "\n".join(f"{name}: {value}" for name, value in ticket.items())


def build_without_forbidden(ticket: Ticket) -> str:
    return build_all({k: v for k, v in ticket.items() if k not in FORBIDDEN})


# endregion: loose
