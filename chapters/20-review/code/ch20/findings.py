"""What to do after a round of review."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass

# region: next
SMALL = ("minor", "nit")


@dataclass(frozen=True)
class Finding:
    id: str
    cause: str
    severity: str
    open: bool = True


def next_step(findings: Sequence[Finding], defined: frozenset[str]) -> str:
    causes = Counter(finding.cause for finding in findings)
    serious = [f for f in findings if f.open and f.severity not in SMALL]
    if not serious:
        return "stop, with a name"
    for finding in serious:
        if causes[finding.cause] > 1 and finding.cause not in defined:
            return f"define: {finding.cause}"
    return "repair, then review again"


# endregion: next
