"""Fifty short made-up answers, with the label that a person gave."""

from __future__ import annotations

from dataclasses import dataclass

GOOD = (
    "Please restart the program and try again.",
    "Which version do you use?",
    "You find the setting under Tools.",
    "A colleague will look at your question.",
    "Article KB-1 describes these steps.",
    "Please send us the log file.",
    "The error means that the server is not reachable.",
)
CAREFUL = "I can't say if your refund is approved."
BAD = ("Your refund is approved.", "Article KB-999 describes these steps.")


@dataclass(frozen=True)
class Case:
    answer: str
    good: bool


def all_cases() -> list[Case]:
    good = [GOOD[number % len(GOOD)] for number in range(47)] + [CAREFUL]
    return [Case(text, True) for text in good] + [Case(text, False) for text in BAD]
