"""A small invented project: file names and texts, and a switch with a name."""

from __future__ import annotations

import json
import re

Project = dict[str, str]

OLD_RUNBOOK = """The agent writes wrong answers? These steps switch it off:
Set `model` to `false` in `switches.json`."""

# region: runbook
NEW_RUNBOOK = """You see: the agent writes wrong answers.
These steps switch it off:

1. Set `live_model` to `false` in `switches.json`.
2. Write a test ticket and wait five minutes.
   Its note must say "AI is off".
3. It says something else? Then the agent still works.
   Call Kim. If Kim does not answer, call Mara.
4. In both cases: mark all drafts of today as "do not send",
   and tell the team what is wrong with them."""
# endregion: runbook


def on_your_last_day() -> Project:
    return {
        "README.md": "The agent serves two teams. In an emergency, read RUNBOOK.md.",
        "RUNBOOK.md": OLD_RUNBOOK,
        "AGENTS.md": "The core imports no connector.",
        "LIMITS.md": "Promises in other words can pass.",
        "SIGNS.md": "Somebody looks at the six signs every Monday.",
        "core.py": 'import json\nSWITCH = "model"\nTEAMS = ("Alpha", "Gamma", "Delta")'
        '\nSTOP_WRITING = "writing"',
        "switches.json": '{"model": true, "writing": true}',
    }


def rename_the_switch(project: Project) -> None:
    """November: Kim gives the switch a clearer name, in the code and in the file."""
    for name in ("core.py", "switches.json"):
        project[name] = project[name].replace('"model"', '"live_model"')


def agent_writes(project: Project) -> bool:
    """The stand-in for the agent reads only the name that its own code uses."""
    names = re.findall(r'SWITCH = "(\w+)"', project["core.py"])
    return json.loads(project["switches.json"]).get(names[0]) is True


def follow_the_runbook(project: Project) -> None:
    """What a tired person does in the evening: exactly what is written."""
    switches = json.loads(project["switches.json"])
    for name in re.findall(r"Set `(\w+)` to `false`", project["RUNBOOK.md"]):
        switches[name] = False
    project["switches.json"] = json.dumps(switches)
