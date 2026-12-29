"""One table of signals, and the function that reads it."""

from __future__ import annotations

from collections.abc import Iterable

# region: policy
RISK = {
    "long wait": "LOW",
    "licence transfer": "HIGH",
    "not an administrator": "HIGH",
    "not fully read": "HIGH",
    "refund": "HIGH",
    "risky topic": "HIGH",
    "role differs": "HIGH",
    "role not known": "HIGH",
    "topic not known": "HIGH",
}


def decide(signals: Iterable[str]) -> tuple[str, list[str]]:
    found = dict.fromkeys(signals)  # each name once, in the same order
    reasons = [name for name in found if RISK.get(name, "HIGH") != "LOW"]
    return ("ask a person" if reasons else "go on"), reasons


# endregion: policy

#: The four topics of chapter 6. The support team decides about the levels.
TOPICS = {"connection": "LOW", "installation": "LOW", "other": "LOW", "invoice": "HIGH"}


def topic_signals(topic: str | None) -> list[str]:
    """The topic comes from the model, so it can only add a reason to stop."""
    if topic is None or topic not in TOPICS:
        return ["topic not known"]
    return ["risky topic"] if TOPICS[topic] != "LOW" else []
