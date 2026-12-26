"""Two ways to decide whether a build is good."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from .results import Result


# region: first
def first(results: Sequence[Result]) -> str:
    failed = [result.name for result in results if result.state == "failed"]
    return f"stop: {', '.join(failed)}" if failed else "green"


# endregion: first


# region: second
def second(
    results: Sequence[Result], expected: Sequence[str], may_skip: Mapping[str, str]
) -> str:
    bad = [r.name for r in results if r.state not in ("passed", "skipped")]
    if bad:
        return f"stop: {', '.join(bad)}"
    done = {r.name for r in results if r.state == "passed"}
    skipped = [r for r in results if r.state == "skipped" and r.reason]
    done |= {r.name for r in skipped if may_skip.get(r.name) == r.reason}
    missing = [name for name in expected if name not in done]
    if not expected:
        return "not checked: nobody wrote down what to expect"
    return f"not checked: {', '.join(missing)}" if missing else "green"


# endregion: second
