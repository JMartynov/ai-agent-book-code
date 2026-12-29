"""Compares the ids and codes in an answer with what the model was given."""

from __future__ import annotations

import re

# region: checks
EXACT_VALUE = re.compile(r"\b[A-Z]{2,}-\d+\b")


def missing_loose(answer: str, evidence: str) -> list[str]:
    return [v for v in EXACT_VALUE.findall(answer) if v not in evidence]


def missing(answer: str, evidence: str) -> list[str]:
    seen = set(EXACT_VALUE.findall(evidence))
    return [v for v in EXACT_VALUE.findall(answer) if v not in seen]


# endregion: checks


# region: articles
# At most one character between KB and the digits.
# With more, "100 KB, 50 files" would contain article KB-50.
ARTICLE = re.compile(r"\bKB\W?(\d+)", re.I)


def not_our_articles(answer: str, ours: set[str]) -> list[str]:
    """``ours`` has the numbers of the articles that the model was given."""
    named = [f"KB-{digits}" for digits in ARTICLE.findall(answer)]
    return [number for number in named if number not in ours]


# endregion: articles


# region: customer
def only_from_the_customer(answer: str, ticket: str, articles: str) -> list[str]:
    in_ticket = set(EXACT_VALUE.findall(ticket))
    return [v for v in missing(answer, articles) if v in in_ticket]


# endregion: customer


# region: remark
def remark(answer: str, ticket: str, articles: str) -> str:
    ours = set(EXACT_VALUE.findall(answer)) & set(EXACT_VALUE.findall(articles))
    doubtful = set(only_from_the_customer(answer, ticket, articles))
    return (
        f"Found in our articles: {', '.join(sorted(ours)) or 'nothing'}. "
        f"Named only by the customer: {', '.join(sorted(doubtful)) or 'nothing'}. "
        "Not checked: the meaning, and all other numbers."
    )


# endregion: remark
