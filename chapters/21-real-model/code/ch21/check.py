"""Two ways to find out whether a customer has got a reply."""

from __future__ import annotations

from .play import Result


# region: check
def by_own_report(result: Result) -> bool:
    return "written the reply" in result.says


def by_state(result: Result) -> bool:
    asked = [m for m in result.stored if m.who == "customer"]
    replies = [m for m in result.stored if m.who == "agent" and m.text.strip()]
    return len(replies) == len(asked) > 0


# endregion: check
