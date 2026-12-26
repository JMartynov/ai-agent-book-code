"""Second version: a source, an end, and a list of all places."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

from ch15.places import Place
from ch15.trust import Text, summarise

KEYS = frozenset({"language", "platform", "edition"})
LIFE = timedelta(days=30)


class NotListed(Exception):
    pass


@dataclass(frozen=True)
class Note:
    customer: str
    content: Text
    ends: date


# region: facts
class Facts:
    def __init__(self) -> None:
        self.values: dict[tuple[str, str], str] = {}

    def remember(self, customer: str, key: str, value: str) -> None:
        if key not in KEYS:
            raise NotListed(key)
        self.values[customer, key] = value

    def get(self, customer: str, key: str, live: str | None) -> str | None:
        return live if live is not None else self.values.get((customer, key))


# endregion: facts


# region: clean
def clean(places: list[Place], customer: str) -> list[str]:
    """Returns the places that still hold something."""
    for place in places:
        try:
            place.erase(customer)
        except OSError:
            continue  # the search below reports it
    return [place.name for place in places if place.holds(customer)]


# endregion: clean


class Memory:
    def __init__(self, places: list[Place]) -> None:
        self.places = places
        self.table, *self.others = places
        self.facts = Facts()

    def remember(self, customer: str, parts: list[Text], today: date) -> None:
        note = Note(customer, summarise(parts), today + LIFE)
        self.table.store(customer, note)
        for place in self.others:
            place.store(customer, note.content.text)

    def recall(self, customer: str, today: date) -> list[Text]:
        notes = [note for _, note in self.table.copies if isinstance(note, Note)]
        mine = [note for note in notes if note.customer == customer]
        return [note.content for note in mine if today < note.ends]

    def forget(self, customer: str) -> list[str]:
        old = self.facts.values
        self.facts.values = {k: v for k, v in old.items() if k[0] != customer}
        return clean(self.places, customer)
