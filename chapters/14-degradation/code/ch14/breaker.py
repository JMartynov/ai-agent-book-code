"""Stop asking a service that is down, and try again later."""

from __future__ import annotations

from collections.abc import Callable


# region: breaker
class Breaker:
    def __init__(self, limit: int, pause: float, clock: Callable[[], float]) -> None:
        self.limit, self.pause, self.clock = limit, pause, clock
        self.failures = 0
        self.opened_at = 0.0

    def allows(self) -> bool:
        if self.failures < self.limit:
            return True
        if self.clock() < self.opened_at + self.pause:
            return False
        self.opened_at = self.clock()  # one probe, the others keep waiting
        return True

    def success(self) -> None:
        self.failures = 0

    def failure(self) -> None:
        self.failures += 1
        self.opened_at = self.clock()


# endregion: breaker
