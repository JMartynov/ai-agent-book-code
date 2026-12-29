"""Starts a run for each change of the ticket."""

from __future__ import annotations

from collections.abc import Callable

from ch13.desk import Ticket

LIMIT = 4  # only for the example, which would never end without it


# region: watch
def watch(
    ticket: Ticket, answer: Callable[[Ticket], str], ignore: Callable[[Ticket], bool]
) -> list[str]:
    results: list[str] = []
    handled = 0
    while handled != ticket.version and len(results) < LIMIT:
        handled = ticket.version
        results.append("ignored" if ignore(ticket) else answer(ticket))
    return results


# endregion: watch
