"""A trace of a run with a real customer: numbers and short names, and no sentences."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# region: trace
KEYS = frozenset({"articles_found", "model", "round", "risk"})
SHORT = re.compile(r"[A-Za-z0-9_.:-]{1,40}")


@dataclass
class Trace:
    values: dict[str, int | str] = field(default_factory=dict)
    refused: int = 0

    def add(self, key: str, value: int | str) -> None:
        safe = isinstance(value, int) or SHORT.fullmatch(value) is not None
        if key in KEYS and safe:
            self.values[key] = value
        else:
            self.refused += 1


# endregion: trace
