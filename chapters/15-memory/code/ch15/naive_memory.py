"""First version: keep a summary, without a source and without an end."""

from __future__ import annotations

from ch15.places import Place
from ch15.trust import KNOWN, rewrite


# region: memory
class NaiveMemory:
    def __init__(self, places: list[Place]) -> None:
        self.table, *self.others = places

    def remember(self, customer: str, messages: list[str]) -> None:
        summary = rewrite(messages)
        for place in (self.table, *self.others):
            place.store(customer, summary)

    def prompt(self, customer: str) -> str:
        mine = [text for owner, text in self.table.copies if owner == customer]
        return "\n".join([KNOWN, *(f"  {text}" for text in mine)])


# endregion: memory
