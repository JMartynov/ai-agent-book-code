"""Chapters 1 and 10: code decides which topics belong to a person.

Different from chapter 10: one list of words, and only one kind of decision.
"""

from __future__ import annotations

PERSON_ONLY = {"refund": "money", "money back": "money", "lawyer": "legal"}


def needs_a_person(asked: str) -> str | None:
    text = asked.lower()
    return next((why for word, why in PERSON_ONLY.items() if word in text), None)
