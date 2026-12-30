"""Three ways to play several tries. They answer different questions."""

from __future__ import annotations

from collections.abc import Callable


# region: until-green
def until_green(play: Callable[[], str], tries: int = 3) -> bool:
    return any(play() == "good" for _ in range(tries))


# endregion: until-green


# region: count-all
def count_all(play: Callable[[], str], tries: int = 3) -> bool:
    results = [play() for _ in range(tries)]
    return all(result == "good" for result in results)


# endregion: count-all


# region: collect
def collect(play: Callable[[], str], tries: int = 3, spare: int = 2) -> list[str]:
    """Repeats a try that got no answer. An answer is never replaced."""
    answers: list[str] = []
    while len(answers) < tries:
        outcome = play()
        if outcome != "no answer":
            answers.append(outcome)
        elif spare:
            spare -= 1
        else:
            break
    return answers


# endregion: collect


def chance_until_green(failure_rate: float, tries: int = 3) -> float:
    return 1 - failure_rate**tries


def chance_all_good(failure_rate: float, tries: int = 3) -> float:
    return (1 - failure_rate) ** tries
