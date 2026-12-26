"""Sentences with an owner, a date and, if possible, a check."""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date

from .project import Project, settings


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
    if claim.is_true is None and today >= claim.look_again:
        return "look again"
    return "true" if claim.is_true is not None else "believed"


# endregion: claim


# region: checks
def runbook_names_exist(project: Project) -> bool:
    names = re.findall(r"Set `(\w+)`", project["RUNBOOK.md"])
    return bool(names) and set(names) <= set(settings(project))


def nothing_is_built(project: Project) -> bool:
    return "test_core.py" not in project


def core_knows_no_connector(project: Project) -> bool:
    return "connector" not in project["core.py"]


# endregion: checks
