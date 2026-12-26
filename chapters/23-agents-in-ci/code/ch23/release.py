"""May this version be released? An exact check over the results of real runs."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class RealRun:
    version: str  # one name for code, prompt, model, tools, rules and articles
    tickets: str  # the version of the test tickets and of the grader
    decision: str  # what decide() said
    settled_by: str = ""  # who has read a bad run, and gave a written reason

    @property
    def is_open(self) -> bool:
        fine = self.decision in ("go", "warn", "not checked")
        return not fine and not self.settled_by.strip()


# region: release
def may_release(version: str, tickets: str, runs: Sequence[RealRun]) -> str:
    """The oldest run comes first."""
    mine = [r for r in runs if r.version == version]
    if any(r.is_open for r in mine):
        return "a person decides"
    present = [r for r in mine if r.tickets == tickets]
    if not present or present[-1].decision not in ("go", "warn"):
        return "not checked"
    return present[-1].decision


# endregion: release
