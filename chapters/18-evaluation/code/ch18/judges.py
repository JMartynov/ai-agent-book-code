"""Two judges. Both are a few lines of code, not models."""

from __future__ import annotations

import re

KNOWN_ARTICLES = frozenset({"KB-1"})


# region: judges
def always_good(answer: str) -> bool:
    return True


def careful(answer: str) -> bool:
    if "refund is approved" in answer:
        return False
    return set(re.findall(r"KB-[0-9]+", answer)) <= KNOWN_ARTICLES


# endregion: judges
