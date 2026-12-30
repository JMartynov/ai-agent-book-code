"""The same rename, and somebody notices: ``python -m ch30.after``."""

from __future__ import annotations

from datetime import date

from .claims import STEPS, state
from .project import (
    NEW_RUNBOOK,
    agent_writes,
    follow_the_runbook,
    on_your_last_day,
    rename_the_switch,
)

NOVEMBER = date(2027, 11, 16)


def main() -> None:
    project = on_your_last_day()
    rename_the_switch(project)
    print("November, Kim renames the switch")
    print(f"  the steps in RUNBOOK.md: {state(STEPS, project, NOVEMBER)}")

    project["RUNBOOK.md"] = NEW_RUNBOOK
    print("Kim corrects the page")
    print(f"  the steps in RUNBOOK.md: {state(STEPS, project, NOVEMBER)}")

    follow_the_runbook(project)
    print("December, the colleague follows the page")
    print(f"  the agent goes on: {'yes' if agent_writes(project) else 'no'}")


if __name__ == "__main__":
    main()
