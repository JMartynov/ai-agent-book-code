"""A small pipeline as data, and a check that reads it."""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Step:
    name: str
    uses: str = ""  # the action of somebody else
    run: str = ""  # our own command
    keys: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Workflow:
    steps: tuple[Step, ...]
    rights: str = "read"
    required: frozenset[str] = field(default_factory=frozenset)


PINNED = re.compile(r"@[0-9a-f]{40}$")
# Two well-known places. There are more.
STRANGER = re.compile(r"\$\{\{\s*github\.(event|head_ref)\b")


# region: problems
def problems(workflow: Workflow) -> list[str]:
    found = [
        f"{step.name}: the action is not pinned to a commit"
        for step in workflow.steps
        if step.uses and not PINNED.search(step.uses)
    ]
    found += [
        f"{step.name}: text of a stranger inside a command"
        for step in workflow.steps
        if STRANGER.search(step.run)
    ]
    if workflow.rights not in ("none", "read"):
        found.append("the whole pipeline may write")
    if sum(bool(step.keys) for step in workflow.steps) > 1:
        found.append("more than one step has keys")
    return found


# endregion: problems


# region: weaker
def weaker(before: Workflow, after: Workflow) -> list[str]:
    return sorted(before.required - after.required)


# endregion: weaker
