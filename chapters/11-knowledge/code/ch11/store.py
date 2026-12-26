"""One table and one full-text index, in memory."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterable

from ch11.articles import Article


def build(articles: Iterable[Article]) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE VIRTUAL TABLE words USING fts5(title, body)")
    except sqlite3.OperationalError as error:
        raise RuntimeError("this SQLite was built without FTS5") from error
    db.execute(
        "CREATE TABLE articles (id TEXT, team TEXT, status TEXT, valid_to TEXT, "
        "replaced_by TEXT)"
    )
    for a in articles:
        row = (a.id, a.team, a.status, a.valid_to, a.replaced_by)
        number = db.execute(
            "INSERT INTO articles VALUES (?, ?, ?, ?, ?)", row
        ).lastrowid
        db.execute(
            "INSERT INTO words (rowid, title, body) VALUES (?, ?, ?)",
            (number, a.title, a.body),
        )
    return db
