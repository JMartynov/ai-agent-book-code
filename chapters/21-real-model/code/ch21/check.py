"""Two ways to find out whether each message of a customer has got its draft."""

from __future__ import annotations

from collections.abc import Sequence

from ch21.play import Result


def by_own_report(result: Result) -> bool:
    return "written the draft" in result.says


# region: state
def by_state(result: Result, expected: Sequence[str]) -> bool:
    """`expected`: "draft" or "no draft" for each round, up to the first stop."""
    found: list[str] = []
    for message in result.stored:
        if message.who == "customer":
            found.append("no draft")
        elif message.text.strip():
            found[-1] = "draft"
    return found == list(expected)


# endregion: state
