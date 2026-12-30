"""Hides order numbers in a text: the old rule, Kim's rule, and the repaired one."""

from __future__ import annotations

import re


# region: rules
def old_mask(text: str) -> str:
    return re.sub(r"\b[0-9]{6}\b", "[order]", text)


def new_mask(text: str) -> str:
    words = text.split(" ")
    hidden = ["[order]" if re.fullmatch(r"[0-9]{6}", w) else w for w in words]
    return " ".join(hidden)


# endregion: rules


# region: repaired
def mask(text: str) -> str:
    return re.sub(r"[0-9]{6,}", "[order]", text)


# endregion: repaired
