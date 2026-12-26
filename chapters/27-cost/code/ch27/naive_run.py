"""The wrong first version: it watches the cost, but the worker does not listen."""

from __future__ import annotations

from collections.abc import Mapping

from .service import FakeService


# region: naive
class Watcher:
    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.spent = 0
        self.stopped = False

    def saw(self, cost: int | None) -> None:
        self.spent += cost or 0
        if self.spent >= self.limit and not self.stopped:
            self.stopped = True
            print("  stopped at the budget")


def work(calls: int, service: FakeService, watcher: Watcher) -> None:
    for _ in range(calls):
        watcher.saw(service.call())


def run(tasks: Mapping[str, int], service: FakeService, limit: int) -> None:
    watcher = Watcher(limit)
    for calls in tasks.values():
        if not watcher.stopped:
            work(calls, service, watcher)


# endregion: naive
