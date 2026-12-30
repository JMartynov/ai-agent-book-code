"""Four sentences on a Thursday in December: ``python -m ch30.review``."""

from __future__ import annotations

from datetime import date

from .claims import CLAIMS, state, stops_the_build
from .project import on_your_last_day, rename_the_switch

THURSDAY = date(2027, 12, 9)


def main() -> None:
    project = on_your_last_day()
    rename_the_switch(project)
    for claim in CLAIMS:
        found = state(claim, project, THURSDAY)
        stop = "stops the build" if stops_the_build(found) else ""
        line = f"{claim.file:<11}{claim.text:<27}{found:<12}{stop}"
        print(line.rstrip())


if __name__ == "__main__":
    main()
