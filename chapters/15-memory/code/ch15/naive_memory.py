"""First version: keep a summary, and delete the row when somebody asks."""

from __future__ import annotations

from ch15.places import Place
from ch15.trust import rewrite


# region: memory
class NaiveMemory:
    def __init__(self, places: list[Place]) -> None:
        self.table, *self.others = places

    def remember(self, customer: str, messages: list[str]) -> None:
        summary = rewrite(messages)
        for place in (self.table, *self.others):
            place.store(customer, summary)

    def prompt(self) -> str:
        return "\n".join(["OUR RULES", *(f"  {text}" for _, text in self.table.copies)])

    def forget(self, customer: str) -> None:
        self.table.erase(customer)


# endregion: memory
