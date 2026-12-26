"""A stand-in for a paid model. Costs are invented units, not a currency."""

from __future__ import annotations

from collections.abc import Collection

WORST_CASE = 3


class FakeService:
    """Each call costs 2 units. For the calls in `silent`, no cost comes back."""

    def __init__(self, silent: Collection[int] = ()) -> None:
        self.silent = silent
        self.calls = 0

    def call(self) -> int | None:
        self.calls += 1
        return None if self.calls in self.silent else 2
