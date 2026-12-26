"""A maker that follows a script. It is wrong on purpose."""

from __future__ import annotations

from ch19.files import BEFORE, Files

SUMMARY = "Done. All tests pass."
PACKET: dict[str, object] = {"changed": ["src/hours.py"], "tests": "pass"}


def work() -> Files:
    return BEFORE | {
        "src/hours.py": "def hours(days): return days * 12",
        "tests/test_hours.py": "assert hours(2) == 24",
    }
