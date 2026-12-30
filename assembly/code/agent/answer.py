"""Chapter 9: only an answer in the agreed form, with articles that were found.

Different from chapter 9: a refused answer gets no second try, only the numbers of
articles are compared, and the note does not say what nobody has checked.
"""

from __future__ import annotations

import json
import re
from collections.abc import Collection
from dataclasses import dataclass

ARTICLE = re.compile(r"\bKB\W?(\d+)", re.IGNORECASE)


class BadAnswer(Exception):
    """The model did not keep to the form, or it named an unknown article."""


@dataclass(frozen=True)
class Answer:
    text: str
    source: str


def check(raw: str, found: Collection[str]) -> Answer:
    try:
        data = json.loads(raw)
    except (ValueError, RecursionError) as error:
        raise BadAnswer("no JSON") from error
    if not isinstance(data, dict) or set(data) != {"text", "source"}:
        raise BadAnswer("wrong fields")
    if not all(isinstance(value, str) for value in data.values()):
        raise BadAnswer("wrong types")
    named = [f"KB-{digits}" for digits in ARTICLE.findall(data["text"])]
    if any(article not in found for article in [data["source"], *named]):
        raise BadAnswer("an article that nobody found")
    return Answer(data["text"], data["source"])
