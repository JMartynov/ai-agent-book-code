"""The same sentence with a source and an end: ``python -m ch15.after``."""

from __future__ import annotations

from datetime import date

from ch15.before import MESSAGE
from ch15.memory import Memory
from ch15.model import draft
from ch15.places import places
from ch15.trust import Text, Trust, prompt

CHECKED = "colleague: Restart the server only in the evening."


def show(memory: Memory, name: str, today: date) -> None:
    found = prompt(memory.recall("Birch", today))
    print(f"{name}, the memory for the model:")
    print(found)
    print(f"draft: {draft(found)}")


def main() -> None:
    memory = Memory(places())
    said = Text(MESSAGE, Trust.OUTSIDE, "T31")
    memory.remember("Birch", [said], date(2026, 3, 2))
    show(memory, "16 March", date(2026, 3, 16))
    checked = Text(CHECKED, Trust.TEAM, "T40")
    memory.remember("Birch", [checked], date(2026, 3, 17))
    show(memory, "18 March", date(2026, 3, 18))
    show(memory, "20 April", date(2026, 4, 20))


if __name__ == "__main__":
    main()
