"""The same topic at two gates."""

from __future__ import annotations

from ch10.policy import decide

# region: gates
TOPICS = {"connection": "LOW", "refund": "HIGH"}


def topic_signals(topic: str | None) -> list[str]:
    if topic is None or topic not in TOPICS:
        return ["topic not known"]
    return ["risky topic"] if TOPICS[topic] != "LOW" else []


def note_gate(topic: str | None, signals: list[str]) -> tuple[str, list[str]]:
    return decide(signals if topic is None else [*signals, *topic_signals(topic)])


def reply_gate(topic: str | None, signals: list[str]) -> tuple[str, list[str]]:
    return decide([*signals, *topic_signals(topic)])


# endregion: gates
