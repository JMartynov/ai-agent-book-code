"""What the results of one run mean. The rule is written before the run."""

from __future__ import annotations

from collections.abc import Mapping

from .suite import Check


# region: decide
def decide(results: Mapping[Check, str], most_warnings: int = 2) -> str:
    failed = [check for check, word in results.items() if word == "failed"]
    if any(check.kind != "quality" for check in failed) or len(failed) > most_warnings:
        return "stop"
    if not results or set(results.values()) - {"passed", "failed"}:
        return "not checked"
    return "warn" if failed else "go"


# endregion: decide
