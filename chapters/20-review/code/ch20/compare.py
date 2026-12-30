"""Where do two versions differ? ``python -m ch20.compare``."""

from __future__ import annotations

from ch20 import defined, first
from ch20.patched import repair_1
from ch20.ticket import SITUATIONS, Version, play


# region: compare
def differences(old: Version, new: Version) -> list[str]:
    found = []
    for name, read in SITUATIONS.items():
        before, after = play(old, read), play(new, read)
        if before != after:
            found.append(f"{name:<34}{before} -> {after}")
    return found


# endregion: compare


def show(title: str, old: Version, new: Version) -> None:
    print(title)
    for line in differences(old, new):
        print(f"  {line}")


def main() -> None:
    show("first version -> repair 1", first.to_remind, repair_1)
    show("repair 1 -> definition", repair_1, defined.to_remind)


if __name__ == "__main__":
    main()
