"""Two other parts, and how each one fails: ``python -m ch16.others``."""

from __future__ import annotations

from ch16.example_tests import connector_works, tools_work
from ch16.fitting_tests import changed_tools, notes_after_a_lost_answer
from ch16.tools import NOW, SAVED


def main() -> None:
    print("connector")
    print(f"  an example:            {'green' if connector_works() else 'RED'}")
    print(f"  after a lost answer:   {notes_after_a_lost_answer()} notes from one call")
    print("tools")
    print(f"  an example:            {'green' if tools_work() else 'RED'}")
    print(f"  against a saved list:  changed: {', '.join(changed_tools(SAVED, NOW))}")


if __name__ == "__main__":
    main()
