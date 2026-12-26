"""Budgets that are asked before a call, not after it."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


# region: budget
@dataclass
class Budget:
    limit: int
    spent: int = 0
    reserved: int = 0

    def has_room(self, units: int) -> bool:
        return self.spent + self.reserved + units <= self.limit


def reserve(budgets: Sequence[Budget], worst: int) -> bool:
    if not all(budget.has_room(worst) for budget in budgets):
        return False
    for budget in budgets:
        budget.reserved += worst
    return True


def settle(budgets: Sequence[Budget], worst: int, cost: int | None) -> None:
    for budget in budgets:
        budget.reserved -= worst
        budget.spent += worst if cost is None else cost


# endregion: budget
