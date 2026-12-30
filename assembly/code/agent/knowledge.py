"""Chapter 11: the conditions are inside the search.

Different from chapter 11: an article has no end date, and nothing is sorted.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

EVERYBODY = ""


@dataclass(frozen=True)
class Article:
    name: str
    customer: str  # the only customer who may see it, or EVERYBODY
    state: str
    words: frozenset[str]
    text: str


LOGIN = frozenset({"login", "password"})
ARTICLES = (
    Article("KB-38", EVERYBODY, "approved", LOGIN, "Reset it on the login page."),
    Article("KB-35", EVERYBODY, "replaced", LOGIN, "Write to us for a new password."),
    Article("KB-60", "Maple", "approved", LOGIN, "Sign in to the server of Maple."),
)


def search(customer: str, text: str) -> dict[str, str]:
    words = set(re.findall(r"\w+", text.lower()))
    return {
        article.name: article.text
        for article in ARTICLES
        if article.customer in (EVERYBODY, customer)
        and article.state == "approved"
        and article.words & words
    }
