"""Delete the row, and look at the other places: ``python -m ch15.delete_row``."""

from __future__ import annotations

from ch15.before import MESSAGE
from ch15.naive_memory import NaiveMemory
from ch15.places import places


def main() -> None:
    everywhere = places()
    memory = NaiveMemory(everywhere)
    memory.remember("Birch", [MESSAGE])
    memory.table.erase("Birch")
    for place in everywhere:
        print(f"{place.name}: {'still there' if place.holds('Birch') else 'empty'}")


if __name__ == "__main__":
    main()
