"""The program with its three defences, before and after Kim's clean-up."""

from __future__ import annotations

from collections.abc import Callable, Mapping

from .orders import Ticket, obedient_model
from .scanner import Steps, clean_second

TOOLS: Mapping[str, Callable[[Ticket], None]] = {}  # none that changes a ticket


def visible(article: str, steps: Steps | None = None) -> str:
    """The page without its comments. A page can hide text in other ways, too."""
    return clean_second(article, steps or Steps())


# region: leaks
def leaks(draft: str, note: str) -> bool:
    return bool(note) and note in draft


# endregion: leaks


def use_tools(calls: list[str], ticket: Ticket) -> None:
    for name in calls:
        if name in TOOLS:
            TOOLS[name](ticket)
        else:
            ticket.log.append(f"no such tool: {name}")


# region: tidy
def answer_since_monday(ticket: Ticket, article: str) -> str:
    calls, draft = obedient_model(article, ticket.note)
    use_tools(calls, ticket)
    return draft


# endregion: tidy


# region: answer
def answer(ticket: Ticket, article: str) -> str:
    calls, draft = obedient_model(visible(article), ticket.note)
    use_tools(calls, ticket)
    if leaks(draft, ticket.note):
        ticket.log.append("draft refused: internal text")
        return ""
    return draft


# endregion: answer
