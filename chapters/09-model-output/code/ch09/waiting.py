"""The number that the model should not calculate. The events are sorted, and in UTC."""

from __future__ import annotations

from datetime import datetime

from ch09.proposal import RefusedAnswer

# region: events
EVENTS = [
    (datetime(2026, 12, 1, 9, 0), "waiting for us"),
    (datetime(2026, 12, 1, 10, 15), "waiting for customer"),
    (datetime(2026, 12, 1, 14, 0), "waiting for us"),
]
NOW = datetime(2026, 12, 1, 14, 20)
# endregion: events


# region: waiting
def waited_minutes(events: list[tuple[datetime, str]], now: datetime) -> int:
    ends = [start for start, _ in events[1:]] + [now]
    waited = [
        end - start
        for (start, status), end in zip(events, ends, strict=True)
        if status == "waiting for us"
    ]
    return int(sum(part.total_seconds() for part in waited)) // 60


# endregion: waiting


# region: fill
def fill(text: str, minutes: int) -> str:
    filled = text.replace("{waited}", f"{minutes} minutes")
    if "{" in filled or "}" in filled:
        raise RefusedAnswer("a gap that nobody can fill", filled)
    return filled


# endregion: fill
