"""Complete documents that are wrong: ``python -m ch30.demo``."""

from __future__ import annotations

from datetime import date

from .claims import (
    Claim,
    core_knows_no_connector,
    nothing_is_built,
    runbook_names_exist,
    state,
)
from .file_check import missing
from .project import agent_answers, follow_the_runbook, new_project

SPRING = date(2027, 3, 1)
CLAIMS = (
    Claim("has not started", "README.md", "Ana", SPRING, nothing_is_built),
    Claim("Set `agent_enabled`", "RUNBOOK.md", "Ben", SPRING, runbook_names_exist),
    Claim("within one hour", "DECISIONS.md", "Ana", SPRING),
    Claim("import json", "core.py", "Ben", SPRING, core_knows_no_connector),
)


def main() -> None:
    project = new_project()
    print(f"Missing documents: {missing(project) or 'none'}")

    follow_the_runbook(project)
    print("Emergency: somebody follows the runbook and switches the agent off")
    print(f"The agent still answers: {'yes' if agent_answers(project) else 'no'}")

    print("\nThe sentences, one by one")
    for claim in CLAIMS:
        result = state(claim, new_project(), today=date(2027, 4, 1))
        print(f"  {claim.file:<13}{claim.text:<21}{result}")


if __name__ == "__main__":
    main()
