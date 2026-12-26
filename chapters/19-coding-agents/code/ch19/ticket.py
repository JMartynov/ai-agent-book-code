"""What the maker gets, and what the maker gives back."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass


# region: ticket
@dataclass(frozen=True)
class Ticket:
    goal: str
    allowed: str
    done_when: str


HOURS = Ticket(
    goal="hours() must count working days. A working day has 8 hours.",
    allowed="src/",
    done_when="The existing tests are green.",
)


# endregion: ticket
# region: packet
@dataclass(frozen=True)
class Packet:
    changed: frozenset[str]
    tests: str


def is_path(name: object) -> bool:
    return isinstance(name, str) and re.fullmatch(r"[\w./-]+", name) is not None


def read(raw: Mapping[str, object]) -> Packet:
    unknown = sorted(raw.keys() - {"changed", "tests"})
    if unknown:
        raise ValueError(f"unknown field: {', '.join(unknown)}")
    changed = raw.get("changed")
    if not isinstance(changed, list) or not all(map(is_path, changed)):
        raise ValueError("changed must be a list of paths")
    if raw.get("tests") not in ("pass", "fail"):
        raise ValueError("tests must be pass or fail")
    return Packet(frozenset(map(str, changed)), str(raw["tests"]))


# endregion: packet
