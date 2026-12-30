"""Three gates. Each one turns the results of a run into one verdict."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from ch22.results import Result
from ch22.rules import Rules


# region: first
def first(results: Sequence[Result]) -> str:
    failed = [result.name for result in results if result.state == "failed"]
    return f"stop: {', '.join(failed)}" if failed else "green"


# endregion: first


# region: second
def second(results: Sequence[Result], may_skip: Mapping[str, str]) -> str:
    return verdict(results, without_reason(results, may_skip))


def without_reason(results: Sequence[Result], may_skip: Mapping[str, str]) -> list[str]:
    return [
        f"{result.name} ({result.reason})"
        for result in results
        if result.state == "skipped" and may_skip.get(result.name) != result.reason
    ]


def verdict(results: Sequence[Result], unchecked: Sequence[str]) -> str:
    states = [result.state for result in results]
    bad = [r for r in results if r.state not in ("passed", "skipped")]
    if bad:
        return "stop: " + ", ".join(f"{r.name} ({r.reason})" for r in bad)
    if "passed" not in states:
        unchecked = [*unchecked, "no test has passed"]
    return f"not checked: {', '.join(unchecked)}" if unchecked else "green"


# endregion: second


# region: third
def third(results: Sequence[Result], rules: Rules) -> str:
    unchecked = without_reason(results, rules.may_skip)
    return verdict(results, unchecked + off_the_list(results, rules.expected))


def off_the_list(results: Sequence[Result], expected: Sequence[str]) -> list[str]:
    reported = [result.name for result in results]
    gone = [f"{name} (no result)" for name in expected if name not in reported]
    new = [f"{name} (not on the list)" for name in reported if name not in expected]
    return gone + new


# endregion: third
