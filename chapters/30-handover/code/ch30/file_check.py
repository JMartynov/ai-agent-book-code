"""The wrong first check: are all documents there?"""

from __future__ import annotations

import re

from .project import Project

REQUIRED = ("README.md", "RUNBOOK.md", "DECISIONS.md")


# region: files
def missing(project: Project) -> list[str]:
    named = re.findall(r"\b[\w-]+\.md\b", " ".join(project.values()))
    return sorted({*REQUIRED, *named} - set(project))


# endregion: files
