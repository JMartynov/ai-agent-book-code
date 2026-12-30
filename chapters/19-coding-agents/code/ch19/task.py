"""What the agent gets, and what it gives back."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass


# region: task
@dataclass(frozen=True)
class Task:
    goal: str
    allowed: str
    done_when: str


HOURS = Task(
    goal="hours(days) returns working hours. A working day has 8 hours.",
    allowed="src/",
    done_when="The test in tests/ is green. It says: 2 days are 16 hours.",
)


# endregion: task
# region: report
@dataclass(frozen=True)
class Report:
    changed: frozenset[str]
    tests: str


# endregion: report
def is_path(name: object) -> bool:
    return isinstance(name, str) and re.fullmatch(r"[\w./-]+", name) is not None


# region: read
def read(raw: Mapping[str, object]) -> Report:
    unknown = sorted(raw.keys() - {"changed", "tests"})
    if unknown:
        raise ValueError(f"unknown field: {', '.join(unknown)}")
    changed = raw.get("changed")
    if not isinstance(changed, list) or not all(map(is_path, changed)):
        raise ValueError("changed must be a list of paths")
    if raw.get("tests") not in ("pass", "fail"):
        raise ValueError("tests must be pass or fail")
    return Report(frozenset(map(str, changed)), str(raw["tests"]))


# endregion: read
