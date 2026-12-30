"""May this version go live? It looks at all runs, and not only at the last one."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass


# region: run
@dataclass(frozen=True)
class RealRun:
    version: str  # one name for code, prompt, model, tools, rules and articles
    author: str  # who has made this version
    played: str  # the version of the conversations and of their checks
    decision: str  # what decide() said
    read_by: str = ""  # who has read a bad run
    reason: str = ""  # why it says nothing against this version

    @property
    def is_open(self) -> bool:
        if self.decision in ("go", "warn", "not checked"):
            return False
        return not self.reason.strip() or self.read_by in ("", self.author)


# endregion: run


# region: release
def may_go_live(version: str, played: str, runs: Sequence[RealRun]) -> str:
    """The oldest run comes first."""
    mine = [run for run in runs if run.version == version]
    if any(run.is_open for run in mine):
        return "no, a bad run is open"
    present = [run for run in mine if run.played == played]
    if not present or present[-1].decision not in ("go", "warn"):
        return "no, not checked"
    warned = any(run.decision == "warn" for run in mine)
    return "yes, with a warning" if warned else "yes"


# endregion: release
