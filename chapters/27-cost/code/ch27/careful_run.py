"""The second version: the runner owns each step of the worker."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

from .budget import Budget, reserve, settle
from .service import WORST_CASE, FakeService


def identity(tasks: Mapping[str, int], model: str) -> str:
    text = json.dumps([list(tasks.items()), model])
    return hashlib.sha256(text.encode()).hexdigest()


@dataclass
class Progress:
    identity: str
    done: list[str] = field(default_factory=list)


# region: worker
@dataclass
class Worker:
    calls_left: int
    service: FakeService

    def step(self) -> int | None:
        self.calls_left -= 1
        try:
            return self.service.call()
        except (ConnectionError, TimeoutError):
            return None  # the call may have cost something


# endregion: worker


# region: careful
def run(
    tasks: Mapping[str, int],
    model: str,
    service: FakeService,
    budgets: Sequence[Budget],
    progress: Progress,
) -> str:
    if progress.identity != identity(tasks, model):
        raise ValueError("this is not the paused run")
    for name, calls in tasks.items():
        if name in progress.done:
            continue
        worker = Worker(calls, service)
        while worker.calls_left:
            if not reserve(budgets, WORST_CASE):
                return f"paused in {name}"
            settle(budgets, WORST_CASE, worker.step())
        progress.done.append(name)
    return "finished"


# endregion: careful
