"""Two judges. Both are a few lines of code, not models."""

from __future__ import annotations

KNOWN_ARTICLES = ("KB-1",)


# region: judges
def always_good(answer: str) -> bool:
    return True


def careful(answer: str) -> bool:
    if "refund is approved" in answer:
        return False
    return "KB-" not in answer or any(name in answer for name in KNOWN_ARTICLES)


# endregion: judges
