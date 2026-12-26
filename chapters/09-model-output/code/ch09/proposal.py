"""The shape of an answer. Everything that does not fit is refused."""

from __future__ import annotations

import json
from dataclasses import dataclass, fields

TOPICS = ("export", "invoice", "other")


# region: draft
@dataclass(frozen=True)
class Draft:
    topic: str
    text: str
    article: str


# endregion: draft


class RefusedAnswer(Exception):
    pass


# region: lists
def check_lists(given: dict[str, str], article_ids: set[str]) -> None:
    if given["topic"] not in TOPICS:
        raise RefusedAnswer("unknown topic")
    if given["article"] not in article_ids:
        raise RefusedAnswer("unknown article")


# endregion: lists


def parse(answer: str, article_ids: set[str]) -> Draft:
    try:
        given = json.loads(answer)
    except (ValueError, RecursionError):  # broken, a huge number, or too deep
        raise RefusedAnswer("not JSON") from None
    if not isinstance(given, dict):
        raise RefusedAnswer("not an object")
    expected = {field.name for field in fields(Draft)}
    if set(given) != expected:
        raise RefusedAnswer(f"wrong fields: {sorted(set(given) ^ expected)}")
    if not all(isinstance(value, str) for value in given.values()):
        raise RefusedAnswer("a value is not a text")
    check_lists(given, article_ids)
    return Draft(**given)
