"""The draft of the opening, and a print that works on each system."""

from __future__ import annotations

import io
import sys

DRAFT = "✔ Restart the service\n✘ Install a new driver"


def allow_all_signs() -> None:
    """Windows would fail at the marks when the output goes to a file."""
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")


def show(title: str, note: str) -> None:
    print(title)
    for line in note.splitlines():
        print(f"  |{line}")
