"""Is a text about a risky subject? Toy patterns, much shorter than real ones."""

from __future__ import annotations

import re
from dataclasses import dataclass

# region: subjects
SUBJECTS = {
    "refund": r"\brefund|\bmoney back\b",
    "licence transfer": r"\b(move|transfer)\b.*\blicence\b|\blicence belongs to\b",
}


def risky_subjects(text: str) -> list[str]:
    return [
        name
        for name, words in SUBJECTS.items()
        if re.search(words, text, re.IGNORECASE | re.DOTALL)
    ]


# endregion: subjects


def risky_subjects_narrow(text: str) -> list[str]:
    """The words that caused the false alarm are gone, for everybody."""
    words = r"\b(move|transfer)\b.*\blicence\b"
    found = re.search(words, text, re.IGNORECASE | re.DOTALL)
    return ["licence transfer"] if found else []


# region: scan
LIMIT = 200


@dataclass(frozen=True)
class Scan:
    found: list[str]
    complete: bool


def scan(text: str) -> Scan:
    return Scan(risky_subjects(text[:LIMIT]), complete=len(text) <= LIMIT)


def scan_signals(text: str) -> list[str]:
    result = scan(text)
    return result.found if result.complete else [*result.found, "not fully read"]


# endregion: scan
