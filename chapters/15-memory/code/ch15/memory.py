"""Second version: a source, an end, and a list of all places."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

from ch15.places import Place
from ch15.trust import Text, summarise

LIFE = timedelta(days=30)


class NotListed(Exception):
    pass


@dataclass(frozen=True)
class Note:
    customer: str
    content: Text
    ends: date


@dataclass(frozen=True)
class Fact:
    value: str
    source: str
    checked: date
    ends: date


# region: remember
ALLOWED = {
    "platform": {"Windows", "Linux"},
    "language": {"English", "German"},
}
Facts = dict[tuple[str, str], Fact]


def remember(facts: Facts, customer: str, key: str, fact: Fact) -> None:
    if fact.value not in ALLOWED.get(key, set()):
        raise NotListed(key)
    facts[customer, key] = fact


# endregion: remember


# region: get
def get(facts: Facts, customer: str, key: str, live: str | None, today: date) -> str:
    if live is not None:
        return live
    fact = facts.get((customer, key))
    if fact is None or today >= fact.ends:
        return "unknown"
    return f"{fact.value} (from {fact.source}, checked on {fact.checked})"


# endregion: get


# region: clean
def clean(places: list[Place], customer: str) -> list[str]:
    """Returns the places that are not surely empty."""
    left = []
    for place in places:
        try:
            place.erase(customer)
            if place.holds(customer):
                left.append(place.name)
        except OSError:
            left.append(place.name)
    return left


# endregion: clean


class Memory:
    def __init__(self, places: list[Place]) -> None:
        self.places = places
        self.table, *self.others = places
        self.facts: Facts = {}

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
        self.facts = {k: v for k, v in self.facts.items() if k[0] != customer}
        return clean(self.places, customer)
