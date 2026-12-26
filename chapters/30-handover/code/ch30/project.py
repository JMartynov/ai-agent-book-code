"""A small invented project: file names and texts."""

from __future__ import annotations

import re

Project = dict[str, str]

README = """The implementation has not started.
Questions about refunds go to Tom.
In an emergency, read RUNBOOK.md."""

RUNBOOK = """The agent gives wrong answers?
Set `agent_enabled` to `no` in `settings.txt`."""


def new_project() -> Project:
    """Last week, somebody renamed the switch to `ai_enabled`."""
    return {
        "README.md": README,
        "RUNBOOK.md": RUNBOOK,
        "DECISIONS.md": "A first answer within one hour is fast enough.",
        "settings.txt": "ai_enabled = yes",
        "core.py": "import json",
        "test_core.py": "def test_it_answers() -> None: ...",
    }


def settings(project: Project) -> dict[str, str]:
    lines = project["settings.txt"].splitlines()
    return dict(line.split(" = ") for line in lines)


def agent_answers(project: Project) -> bool:
    return settings(project)["ai_enabled"] == "yes"


def follow_the_runbook(project: Project) -> None:
    """What a tired person does at night: exactly what is written."""
    for name in re.findall(r"Set `(\w+)` to `no`", project["RUNBOOK.md"]):
        project["settings.txt"] += f"\n{name} = no"
