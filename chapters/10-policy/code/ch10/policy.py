"""One table of signals, and the function that reads it."""

from __future__ import annotations

from collections.abc import Iterable

# region: policy
RISK = {
    "long wait": "LOW",
    "licence transfer": "HIGH",
    "not an administrator": "HIGH",
    "role differs": "HIGH",
    "role not known": "HIGH",
    "not fully read": "HIGH",
    "risky topic": "HIGH",
    "topic not known": "HIGH",
}


def decide(signals: Iterable[str]) -> tuple[str, list[str]]:
    reasons = [name for name in signals if RISK.get(name, "HIGH") != "LOW"]
    return ("ask a person" if reasons else "go on"), reasons


# endregion: policy
