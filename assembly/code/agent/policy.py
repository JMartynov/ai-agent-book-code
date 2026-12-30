"""Chapters 1 and 10: code decides which subjects belong to a person.

Different from chapter 10: one list of words, and only one kind of decision.
"""

from __future__ import annotations

PERSON_ONLY = {"refund": "money", "money back": "money", "lawyer": "legal"}


def needs_a_person(text: str) -> str | None:
    words = " ".join(text.lower().split())
    return next((why for word, why in PERSON_ONLY.items() if word in words), None)
