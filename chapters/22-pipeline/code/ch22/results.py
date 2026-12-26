"""Ten results of a test run. Nothing is started here."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    name: str
    state: str  # "passed", "failed" or "skipped"
    reason: str = ""


TEN = (
    Result("rules", "passed"),
    Result("tools", "passed"),
    Result("limits", "passed"),
    Result("retry", "passed"),
    Result("one note", "passed"),
    Result("masking", "passed"),
    Result("search", "passed"),
    Result("linux only", "skipped", "needs Linux"),
    Result("whole ticket", "skipped", "package not installed"),
    Result("bad network", "skipped", "package not installed"),
)
