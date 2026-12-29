"""Invented guides of two invented customers, and the topics that a note may have."""

from __future__ import annotations

from dataclasses import dataclass

TOPICS = ("connection", "invoice", "installation", "other")


@dataclass(frozen=True)
class Guide:
    customer: str
    text: str


GUIDES = [
    Guide("Birch", "Connection guide of Birch: the server is birch-db-2"),
    *(Guide("Birch", f"Connection guide of Birch, page {n}") for n in range(2, 21)),
    Guide("Birch", "Proxy guide of Birch: the port is 8443"),
    Guide("Maple", "Connection guide of Maple: the server is maple-db-7"),
]


def find(customer: str, words: str) -> list[str]:
    wanted = words.lower()
    return [
        g.text for g in GUIDES if g.customer == customer and wanted in g.text.lower()
    ]
