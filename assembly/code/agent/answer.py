"""Chapter 9: only an answer in the agreed form, with a source that was found."""

from __future__ import annotations

import json
from collections.abc import Collection
from dataclasses import dataclass


class BadAnswer(Exception):
    """The model did not keep to the form, or it named an unknown source."""


@dataclass(frozen=True)
class Answer:
    text: str
    source: str


def check(raw: str, found: Collection[str]) -> Answer:
    try:
        data = json.loads(raw)
    except ValueError as error:
        raise BadAnswer("no JSON") from error
    if not isinstance(data, dict) or set(data) != {"text", "source"}:
        raise BadAnswer("wrong fields")
    if not all(isinstance(value, str) for value in data.values()):
        raise BadAnswer("wrong types")
    if data["source"] not in found:
        raise BadAnswer("a source that nobody found")
    return Answer(data["text"], data["source"])
