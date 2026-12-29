"""Second version: only allowed articles take part in the search."""

from __future__ import annotations

import re
import sqlite3
from collections import defaultdict

from ch11.articles import ARTICLES
from ch11.search_v1 import MAX_WORDS, match

COMMON = frozenset("a an and can do for how i in is it my on the there to".split())


# region: find
FIND = """
SELECT a.id
FROM words JOIN articles a ON a.rowid = words.rowid
WHERE words MATCH :words
  AND a.team = :team
  AND a.status = 'approved'
  AND a.valid_to >= :today
  AND a.replaced_by IS NULL
ORDER BY bm25(words), a.id
LIMIT 3
"""


def find(db: sqlite3.Connection, words: list[str], team: str, today: str) -> list[str]:
    if not words:
        return []
    given = {"words": match(words), "team": team, "today": today}
    return [id for (id,) in db.execute(FIND, given)]


# endregion: find


# region: query
def query_words(text: str) -> list[str]:
    _, label, problem = text.partition("What happened:")
    words = re.findall(r"\w+", (problem if label else text).lower())
    useful = [word for word in words if word not in COMMON]
    return useful[:MAX_WORDS]


# endregion: query


def search(db: sqlite3.Connection, text: str, team: str, today: str) -> list[str]:
    return find(db, query_words(text), team, today)


# region: disagree
def disagree(found: list[str]) -> dict[str, set[str]]:
    values: dict[str, set[str]] = defaultdict(set)
    for article in ARTICLES:
        if article.id in found and article.fact:
            subject, value = article.fact
            values[subject].add(value)
    return {subject: seen for subject, seen in values.items() if len(seen) > 1}


# endregion: disagree
