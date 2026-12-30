"""Sentences with an owner, a date and, if possible, a check."""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date

from .project import Project, agent_writes, follow_the_runbook


# region: claim
@dataclass(frozen=True)
class Claim:
    text: str
    file: str
    owner: str
    look_again: date
    is_true: Callable[[Project], bool] | None = None


def state(claim: Claim, project: Project, today: date) -> str:
    if claim.text not in project.get(claim.file, ""):
        return "not in the file"
    if claim.is_true is not None and not claim.is_true(project):
        return "false"
    if not claim.owner:
        return "no owner"
    if claim.is_true is not None:
        return "true"
    return "look again" if today >= claim.look_again else "believed"


# endregion: claim


def stops_the_build(state: str) -> bool:
    """A date must not stop the work of somebody else."""
    return state in {"not in the file", "false", "no owner"}


# region: steps
def runbook_stops_the_agent(project: Project) -> bool:
    trial = dict(project)  # a test system, and never the real one
    if not agent_writes(trial):
        return False  # nothing to stop, so this proves nothing
    follow_the_runbook(trial)
    return not agent_writes(trial)


# endregion: steps


def runbook_names_exist(project: Project) -> bool:
    """The weaker check, for a page whose steps nobody can run in a test."""
    names = re.findall(r"Set `(\w+)`", project["RUNBOOK.md"])
    return bool(names) and all(f'"{n}"' in project["core.py"] for n in names)


def core_imports_no_connector(project: Project) -> bool:
    """Simplified: a real test reads the imports, also those inside a function."""
    return re.search(r"^(?:import|from) .*connector", project["core.py"], re.M) is None


SPRING, WINTER = date(2028, 3, 1), date(2027, 12, 1)
STEPS = Claim(
    "These steps switch it off", "RUNBOOK.md", "Kim", SPRING, runbook_stops_the_agent
)
CLAIMS = (
    STEPS,
    Claim(
        "imports no connector", "AGENTS.md", "Kim", SPRING, core_imports_no_connector
    ),
    Claim("Promises in other words can pass.", "LIMITS.md", "Mara", WINTER),
    Claim("Somebody looks at the six signs.", "SIGNS.md", "", SPRING),
)
