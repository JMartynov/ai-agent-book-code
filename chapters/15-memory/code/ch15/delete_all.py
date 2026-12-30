"""Delete in all places of the list, then search: ``python -m ch15.delete_all``."""

from __future__ import annotations

from datetime import date

from ch15.before import MESSAGE
from ch15.memory import Memory
from ch15.places import places
from ch15.trust import Text, Trust


def main() -> None:
    memory = Memory(places())
    said = Text(MESSAGE, Trust.OUTSIDE, "T31")
    memory.remember("Birch", [said], date(2026, 3, 2))
    export = memory.places[2]
    export.locked = True
    left = memory.forget("Birch")
    print(f"first attempt, one file is locked. Still there: {', '.join(left)}")
    export.locked = False
    left = memory.forget("Birch")
    print(f"second attempt. Still there: {', '.join(left) or 'nothing'}")


if __name__ == "__main__":
    main()
