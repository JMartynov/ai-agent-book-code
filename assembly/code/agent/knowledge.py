"""Chapter 11: approved articles, and the access filter is inside the query."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Article:
    name: str
    org: str  # "all", or the only customer who may see it
    state: str
    words: frozenset[str]
    text: str


ARTICLES = (
    Article("KB-1", "all", "approved", frozenset({"login"}), "Reset the password."),
    Article("KB-2", "beta", "approved", frozenset({"login"}), "Ask your own admin."),
    Article("KB-3", "all", "draft", frozenset({"login"}), "Delete the profile."),
)


def search(org: str, asked: str) -> dict[str, str]:
    words = set(re.findall(r"\w+", asked.lower()))
    return {
        article.name: article.text
        for article in ARTICLES
        if article.org in ("all", org)
        and article.state == "approved"
        and article.words & words
    }
