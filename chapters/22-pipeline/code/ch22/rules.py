"""What the gate expects. A change of these rules is compared with the old ones."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class Rules:
    expected: tuple[str, ...]
    may_skip: Mapping[str, str]


# region: rules
RULES = Rules(
    expected=(
        "first line",
        "draft unchanged",
        "limit of runs",
        "one note",
        "note of a colleague",
        "file names",
    ),
    may_skip={"file names": "no Windows here"},
)
# endregion: rules


# region: judge
def judge(before: Rules, after: Rules) -> Rules:
    """The rules for a change: new tests count, and nothing gets easier."""
    new = tuple(name for name in after.expected if name not in before.expected)
    return Rules(before.expected + new, before.may_skip)


# endregion: judge


def weaker(before: Rules, after: Rules) -> list[str]:
    """What a change takes away. A second person has to read this."""
    gone = [name for name in before.expected if name not in after.expected]
    excused = [
        name
        for name, reason in after.may_skip.items()
        if before.may_skip.get(name) != reason
    ]
    return [f"no longer expected: {name}" for name in gone] + [
        f"may now be skipped: {name}" for name in excused
    ]
