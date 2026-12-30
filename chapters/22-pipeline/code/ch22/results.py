"""What a run of the tests reports: one line for each test."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    name: str
    state: str  # "passed", "failed" or "skipped"
    reason: str = ""  # why it was skipped, or what went wrong
