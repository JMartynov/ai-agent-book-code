"""Every page is there, and the agent goes on: ``python -m ch30.before``."""

from __future__ import annotations

from .file_check import missing
from .project import (
    agent_writes,
    follow_the_runbook,
    on_your_last_day,
    rename_the_switch,
)


def main() -> None:
    project = on_your_last_day()
    print(f"Your last day, missing pages: {missing(project) or 'none'}")

    rename_the_switch(project)
    print(f"December, missing pages:      {missing(project) or 'none'}")

    follow_the_runbook(project)
    print("The colleague follows the page")
    print(f"  the file now: {project['switches.json']}")
    print(f"  the agent goes on: {'yes' if agent_writes(project) else 'no'}")


if __name__ == "__main__":
    main()
