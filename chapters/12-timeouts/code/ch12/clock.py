"""A clock that moves when somebody waits, so the example needs no real time."""

from __future__ import annotations

#: Search at once, and then again after each of these waits. Together: 180 seconds.
WAITS = (0, 15, 45, 120)


class Clock:
    def __init__(self) -> None:
        self.now = 0

    def wait(self, seconds: int) -> None:
        self.now += seconds
