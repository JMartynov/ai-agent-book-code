"""First version: search everything, then remove what is not allowed.

A question without any word, such as "???", ends in an error of the database here.
"""

from __future__ import annotations

import re
import sqlite3

MAX_WORDS = 8


# region: query
def query_words(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())[:MAX_WORDS]


def match(words: list[str]) -> str:
    return " OR ".join(f'"{word}"' for word in words)


# endregion: query


# region: search
SEARCH = """
SELECT a.id, a.team, a.status
FROM words JOIN articles a ON a.rowid = words.rowid
WHERE words MATCH ?
ORDER BY bm25(words), a.id
LIMIT 3
"""


def best_three(db: sqlite3.Connection, text: str) -> list[tuple[str, str, str]]:
    return db.execute(SEARCH, [match(query_words(text))]).fetchall()


def search(db: sqlite3.Connection, text: str, team: str) -> list[str]:
    best = best_three(db, text)
    return [id for id, owner, status in best if owner == team and status == "approved"]


# endregion: search
