"""Every command that the book prints must run as it is, from a fresh copy.

The text encoding is the one of Windows when an output goes to a file.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
#: Each file with this line is a command of the book. All others are only imported.
START = 'if __name__ == "__main__":'
DEMOS = [
    path
    for path in sorted(
        [*ROOT.glob("chapters/*/code/*/*.py"), *ROOT.glob("assembly/code/*/*.py")]
    )
    if START in path.read_text(encoding="utf-8")
]


def test_every_chapter_has_a_demo() -> None:
    folders = {demo.parents[2] for demo in DEMOS}

    assert folders == {*ROOT.glob("chapters/*"), ROOT / "assembly"}


@pytest.mark.parametrize(
    "demo", DEMOS, ids=lambda demo: f"{demo.parent.name}.{demo.stem}"
)
def test_the_demo_runs_with_plain_python(demo: Path) -> None:
    done = subprocess.run(
        [sys.executable, "-m", f"{demo.parent.name}.{demo.stem}"],
        cwd=demo.parents[1],
        env={**os.environ, "PYTHONUTF8": "0", "PYTHONIOENCODING": "cp1252"},
        capture_output=True,
        encoding="utf-8",
        timeout=30,
        check=False,
    )

    assert (done.returncode, done.stderr) == (0, "")
    assert done.stdout.strip()
