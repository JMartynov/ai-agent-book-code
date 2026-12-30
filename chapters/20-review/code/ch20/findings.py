"""What to do after a round of review."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass


# region: finding
@dataclass(frozen=True)
class Finding:
    what: str
    cause: str  # the question that nobody had answered
    severity: str  # "serious" or "small"
    open: bool = True  # the checker closes it, in the next round


# endregion: finding


# region: next
def next_step(findings: Sequence[Finding], defined: frozenset[str]) -> str:
    serious = [f for f in findings if f.open and f.severity != "small"]
    if not serious:
        return "stop, with a name"
    seen = Counter(finding.cause for finding in findings)
    for finding in serious:
        if finding.cause in defined:
            return f"correct the definition: {finding.cause}"
        if seen[finding.cause] > 1:
            return f"define: {finding.cause}"
    return "repair, then review again"


# endregion: next
