"""One function and two repairs: ``python -m ch20.before``."""

from __future__ import annotations

from ch20 import first
from ch20.patched import repair_1, repair_2
from ch20.ticket import SITUATIONS, Version, play

VERSIONS: list[Version] = [first.to_remind, repair_1, repair_2]
WANTED = {
    "a long text gets cut": 1,
    "colleague's note, after reminder": 1,
    "second message, before reminder": 2,
}


def main() -> None:
    print(f"{'reminders in one ticket':<34}wanted  first  repair 1  repair 2")
    for name, wanted in WANTED.items():
        one, two, three = (len(play(v, SITUATIONS[name])) for v in VERSIONS)
        print(f"{name:<34}{wanted:>6}{one:>7}{two:>10}{three:>10}")


if __name__ == "__main__":
    main()
