"""Every command that the book prints must run as it is, from a fresh copy."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DEMOS = sorted(
    [*ROOT.glob("chapters/*/code/*/*demo.py"), *ROOT.glob("assembly/code/*/demo.py")]
)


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
        capture_output=True,
        encoding="utf-8",
        timeout=30,
        check=False,
    )

    assert (done.returncode, done.stderr) == (0, "")
    assert done.stdout.strip()
