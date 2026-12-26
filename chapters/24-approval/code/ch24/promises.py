"""Shows the promises of a text as a list. It finds patterns, not meaning."""

from __future__ import annotations

import re

NUMBER = r"\d+(?:[.,]\d+)*"
UNIT = r"(?:euros?|percent|minutes?|hours?|days?|weeks?|months?|computers?)"
PROMISE = re.compile(
    rf"\b{NUMBER} {UNIT}\b|\b(?:not|never|without|free|always)\b", re.I
)


# region: promises
def promises(text: str) -> list[str]:
    return [found.group().lower() for found in PROMISE.finditer(text)]


# endregion: promises


def changed(old: str, new: str) -> list[str]:
    before = promises(old)
    return [promise for promise in promises(new) if promise not in before]
