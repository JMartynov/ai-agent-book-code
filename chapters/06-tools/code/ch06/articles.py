"""Invented help articles of two invented customers, and the accepted topics."""

from __future__ import annotations

from dataclasses import dataclass

TOPICS = ("connection", "invoice", "installation", "other")


@dataclass(frozen=True)
class Article:
    customer: str
    text: str


ARTICLES = [
    *(Article("Birch", f"Connection guide, part {n}") for n in range(1, 21)),
    Article("Maple", "Connection guide: our secret host is maple-db-7"),
]


def find(customer: str, words: str) -> list[str]:
    wanted = words.lower()
    return [
        a.text for a in ARTICLES if a.customer == customer and wanted in a.text.lower()
    ]
