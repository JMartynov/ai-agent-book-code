"""A clock that moves when somebody waits, so the example needs no real time."""

from __future__ import annotations


class Clock:
    def __init__(self) -> None:
        self.now = 0

    def wait(self, seconds: int) -> None:
        self.now += seconds
