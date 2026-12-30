"""One normal ticket, then all runs of the chapter: ``python -m agent.demo``."""

from __future__ import annotations

from . import after, before, names
from .scene import new_parts
from .work import keep_running


def main() -> None:
    parts = new_parts()
    keep_running(parts)
    print("A QUIET NIGHT")
    print(f"path: {' > '.join(parts.runs[0].path)}")
    print(f"the model reads:\n{parts.model.prompts[0]}")
    print(f"a colleague reads:\n{parts.desk.notes('T1')[0]}")
    print("\nA RESTART, FIRST WIRING")
    before.main()
    print("\nTHREE NAMES")
    names.main()
    print("\nA RESTART, SECOND WIRING")
    after.main()


if __name__ == "__main__":
    main()
