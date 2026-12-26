"""Four numbers for the same judge."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from ch18.cases import Case

Judge = Callable[[str], bool]


# region: agreement
def agreement(cases: Sequence[Case], judge: Judge) -> float:
    return sum(judge(case.answer) == case.good for case in cases) / len(cases)


def kappa(cases: Sequence[Case], judge: Judge) -> float:
    n = len(cases)
    person_good = sum(case.good for case in cases) / n
    judge_good = sum(judge(case.answer) for case in cases) / n
    chance = person_good * judge_good + (1 - person_good) * (1 - judge_good)
    if chance == 1:
        return 0.0  # both used one word only: Kappa says nothing
    return (agreement(cases, judge) - chance) / (1 - chance)


def bad_found(cases: Sequence[Case], judge: Judge) -> tuple[int, int]:
    bad = [case for case in cases if not case.good]
    return sum(not judge(case.answer) for case in bad), len(bad)


def good_refused(cases: Sequence[Case], judge: Judge) -> tuple[int, int]:
    good = [case for case in cases if case.good]
    return sum(not judge(case.answer) for case in good), len(good)


# endregion: agreement
