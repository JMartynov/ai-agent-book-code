"""The rule of chapter 1 about risky subjects, as small as possible."""

from __future__ import annotations


# region: may-write
def may_write(ticket: str) -> bool:
    return "refund" not in ticket.lower()


# endregion: may-write
