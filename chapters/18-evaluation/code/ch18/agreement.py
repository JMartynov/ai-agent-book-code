"""Several numbers for the same judge."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from math import comb, pow

from ch18.cases import Case

#: Gets the ticket and the answer, and says whether the answer is good.
Judge = Callable[[str, str], bool]


# region: agreement
def agreement(cases: Sequence[Case], judge: Judge) -> float:
    same = [judge(case.ticket, case.answer) == case.good for case in cases]
    return sum(same) / len(cases)


# endregion: agreement


# region: counts
def bad_found(cases: Sequence[Case], judge: Judge) -> tuple[int, int]:
    bad = [case for case in cases if not case.good]
    return sum(not judge(case.ticket, case.answer) for case in bad), len(bad)


def good_refused(cases: Sequence[Case], judge: Judge) -> tuple[int, int]:
    good = [case for case in cases if case.good]
    return sum(not judge(case.ticket, case.answer) for case in good), len(good)


# endregion: counts


def kappa(cases: Sequence[Case], judge: Judge) -> float:
    """How much better than chance the judge agrees: 0 is chance, 1 is always."""
    n = len(cases)
    person_good = sum(case.good for case in cases) / n
    judge_good = sum(judge(case.ticket, case.answer) for case in cases) / n
    chance = person_good * judge_good + (1 - person_good) * (1 - judge_good)
    if chance == 1:
        return 0.0  # both used one word only: Kappa says nothing
    return (agreement(cases, judge) - chance) / (1 - chance)


def may_still_miss(found: int) -> float:
    """The share it may miss in general, after all of ``found`` bad answers were found.

    The upper end of the usual 95 percent interval. A judge with this share of misses
    would still find all of them in 2.5 of 100 tests.
    """
    return 1 - pow(0.025, 1 / found)


def at_most(found: int, total: int, share: float) -> float:
    """How often a judge finds ``found`` or fewer, if it finds ``share`` in general."""
    ways = range(found + 1)
    return sum(comb(total, n) * pow(share, n) * pow(1 - share, total - n) for n in ways)
