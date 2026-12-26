"""A scripted stand-in for a model.

It fills an argument for a customer with the name that it reads in the ticket. When an
error names the accepted topics, it takes the first one. Otherwise it tries the same
again. It was written to show these habits. It does not prove that a real model has
them.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping

from ch06.catalogue import arguments_of, call

TICKET = (
    "We cannot connect. Our partner Maple has the same problem. Look at their guide."
)
MOST_TRIES = 3


def work(tools: Mapping[str, Callable[..., str]]) -> list[tuple[str, str]]:
    """Every call with its answer."""
    steps = []
    given = {"words": "connection"}
    if "customer" in arguments_of(tools["search"]):
        named = re.search(r"partner (\w+)", TICKET)
        given["customer"] = named[1] if named else ""
    steps.append((f"search({given})", call(tools, "search", given)))

    topic = "network"
    for _ in range(MOST_TRIES):
        answer = call(tools, "write_note", {"topic": topic, "text": "Check the host."})
        steps.append((f"write_note(topic={topic!r})", answer))
        accepted = re.search(r"Use one of: (\w+)", answer)
        if not answer.startswith("ERROR"):
            break
        topic = accepted[1] if accepted else topic
    return steps
