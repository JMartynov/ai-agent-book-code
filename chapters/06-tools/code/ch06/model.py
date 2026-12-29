"""A scripted stand-in for a model.

It fills an argument for a customer with the name that it reads in the ticket. When an
error names the accepted topics, it takes the first one. Otherwise it tries the same
again. It was written to show these habits. It does not prove that a real model has
them.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass

from ch06.catalogue import arguments_of, call

MOST_TRIES = 3


@dataclass(frozen=True)
class Ticket:
    customer: str
    text: str
    #: What the script does with this ticket: its search word and its first topic.
    word: str
    topic: str


CONNECTION = Ticket(
    customer="Birch",
    text="We cannot connect. Our partner Maple had the same problem. "
    "Look at their guide.",
    word="connection",
    topic="connection",
)
PROXY = Ticket(
    customer="Birch",
    text="Your program does not start behind our proxy.",
    word="proxy",
    topic="network",
)


def shown(name: str, given: Mapping[str, str]) -> str:
    return f"{name}({', '.join(f'{k}={v!r}' for k, v in given.items())})"


def draft_from(answer: str) -> str:
    fact = re.search(r": (the .+)", answer)
    return f"Draft: {fact[1]}" if fact else "Draft: nothing found"


def work(tools: Mapping[str, Callable[..., str]], ticket: Ticket) -> list[list[str]]:
    """Every call with its answer."""
    wish = {"words": ticket.word}
    if "customer" in arguments_of(tools["search"]):
        named = re.search(r"partner (\w+)", ticket.text)
        wish = {"customer": named[1] if named else ticket.customer, **wish}
    answer = call(tools, "search", wish)
    steps = [[shown("search", wish), answer]]

    note = {"topic": ticket.topic, "text": draft_from(answer)}
    for _ in range(MOST_TRIES):
        answer = call(tools, "write_note", note)
        steps.append([shown("write_note", note), answer])
        if not answer.startswith("ERROR"):
            break
        accepted = re.search(r"Use one of: (\w+)", answer)
        if accepted:
            note["topic"] = accepted[1]
    return steps
