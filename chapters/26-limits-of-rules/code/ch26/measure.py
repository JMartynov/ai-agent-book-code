"""Counts the answers of a rule. It never returns one single score."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable, Iterable


# region: measure
def measure(check: Callable[[str], str], sentences: Iterable[str]) -> Counter[str]:
    return Counter(check(sentence) for sentence in sentences)


# endregion: measure
