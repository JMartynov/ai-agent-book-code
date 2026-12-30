"""The wrong first check: is every page there?"""

from __future__ import annotations

import re

from .project import Project

REQUIRED = ("README.md", "RUNBOOK.md", "LIMITS.md")


# region: files
def missing(project: Project) -> list[str]:
    named = re.findall(r"\b[\w-]+\.md\b", " ".join(project.values()))
    return sorted({*REQUIRED, *named} - set(project))


# endregion: files
