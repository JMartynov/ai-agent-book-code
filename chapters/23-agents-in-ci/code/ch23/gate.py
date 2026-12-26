"""The rule for stopping. It is written before the run and lives next to the checks."""

from __future__ import annotations

from collections.abc import Mapping

from .suite import Check


# region: decide
def decide(results: Mapping[Check, str]) -> str:
    unsafe = [
        c for c, word in results.items() if c.kind != "quality" and word == "failed"
    ]
    if unsafe:
        return "stop"
    if "stopped for money" in results.values() or "needs a person" in results.values():
        return "a person decides"
    if not results or set(results.values()) - {"passed", "failed"}:
        return "not checked"
    return "warn" if "failed" in results.values() else "go"


# endregion: decide
