"""The policy of chapter 1, as small as possible."""

from __future__ import annotations


def may_write(ticket: str) -> bool:
    return "refund" not in ticket.lower()
