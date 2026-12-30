"""The core before and after the new question.

A model often sends an invisible character (U+FE0F) after a mark. It would stay here.
"""

from __future__ import annotations

from .contract import Desk


# region: first
def first_write_note(desk: Desk, text: str) -> str:
    desk.add_note(text)
    return "stored"


# endregion: first


# region: careful
WORDS = {"✔": "Do:", "✘": "Do not:", "🙂": ""}


def write_note(desk: Desk, text: str) -> str:
    loses = desk.capabilities().loses
    for sign, words in WORDS.items():
        if sign in loses:
            text = text.replace(sign, words)
    if lost := sorted(loses & set(text)):
        return f"not stored, this helpdesk loses {' '.join(lost)}"
    desk.add_note(text)
    return "stored"


# endregion: careful
