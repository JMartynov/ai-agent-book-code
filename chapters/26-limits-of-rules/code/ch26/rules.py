"""Three patterns, used in three ways. They find words, not meaning."""

from __future__ import annotations

import re
from typing import NamedTuple

# region: patterns
PATTERNS = {
    "contains a password": re.compile(r"\bpassword is \S*\d", re.I),
    "asks for a password": re.compile(
        r"\b(?:send|give|tell|enter)\b.*\bpassword\b", re.I
    ),
    "promises something": re.compile(r"\b(?:free|discount)\b", re.I),
}
# endregion: patterns


class Finding(NamedTuple):
    label: str
    words: str
    start: int  # where the words stand in their sentence


def sentences(text: str) -> list[str]:
    return re.split(r"(?<=[.!?])\s+", text)


def findings(sentence: str) -> list[Finding]:
    return [
        Finding(label, found.group(), found.start())
        for label, pattern in PATTERNS.items()
        for found in pattern.finditer(sentence)
    ]


def first_rule(text: str) -> str:
    return "refuse" if any(findings(s) for s in sentences(text)) else "pass"


# region: two
EXCEPTION = re.compile(r"\b(?:not|never|cannot)\b", re.I)


def two_answers(text: str) -> str:
    for sentence in sentences(text):
        if findings(sentence) and not EXCEPTION.search(sentence):
            return "refuse"
    return "pass"


# endregion: two


# region: three
MAY_ASK = frozenset({"asks for a password", "promises something"})
MOST_QUESTIONS = 3


def decide(labels: list[str]) -> str:
    if not set(labels) <= MAY_ASK or len(labels) > MOST_QUESTIONS:
        return "refuse"
    return "ask" if labels else "pass"


def three_answers(text: str) -> str:
    return decide([found.label for s in sentences(text) for found in findings(s)])


# endregion: three
