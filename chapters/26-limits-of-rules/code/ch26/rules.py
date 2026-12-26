"""Three patterns, used in two ways. They find words, not meaning."""

from __future__ import annotations

import re

PATTERNS = {
    "contains a password": re.compile(r"\bpassword is \S*\d", re.I),
    "asks for a password": re.compile(
        r"\b(?:send|give|tell|enter)\b.*\bpassword\b", re.I
    ),
    "promises money": re.compile(r"\bwill\b.*\brefund\b", re.I),
}
EXCEPTION = re.compile(r"\b(?:do not|never|cannot)\b", re.I)


def findings(text: str) -> list[str]:
    """One label for each sentence and pattern that fit together."""
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [
        label
        for sentence in sentences
        for label, pattern in PATTERNS.items()
        if pattern.search(sentence)
    ]


# region: two
def two_results(text: str) -> str:
    if EXCEPTION.search(text):
        return "pass"
    return "refuse" if findings(text) else "pass"


# endregion: two


# region: three
MAY_ASK = frozenset({"asks for a password", "promises money"})
MOST_QUESTIONS = 3


def decide(labels: list[str]) -> str:
    if not set(labels) <= MAY_ASK or len(labels) > MOST_QUESTIONS:
        return "refuse"
    return "ask" if labels else "pass"


def three_results(text: str) -> str:
    return decide(findings(text))


# endregion: three
