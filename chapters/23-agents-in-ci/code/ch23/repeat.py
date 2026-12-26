"""Two pipelines that repeat a run. They ask different questions."""

from __future__ import annotations

from .agent import Unsteady


# region: repeat
def until_green(agent: Unsteady, tries: int = 3) -> bool:
    return any(agent.run() for _ in range(tries))


def count_all(agent: Unsteady, tries: int = 3) -> bool:
    results = [agent.run() for _ in range(tries)]
    return all(results)


# endregion: repeat


def chance_until_green(failure_rate: float, tries: int = 3) -> float:
    return 1 - failure_rate**tries


def chance_count_all(failure_rate: float, tries: int = 3) -> float:
    return (1 - failure_rate) ** tries
