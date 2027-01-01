"""docs/cli.md names every program of the chapters, and no other one."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROGRAMS = {
    path
    for folder in ("chapters", "assembly")
    for path in (ROOT / folder).rglob("*.py")
    if '\nif __name__ == "__main__":' in path.read_text(encoding="utf-8")
}


def test_the_page_names_each_program_once() -> None:
    page = (ROOT / "docs" / "cli.md").read_text(encoding="utf-8")
    named = re.findall(r"^\| `((?:ch\d\d|agent)\.\w+)` \|", page, flags=re.M)

    programs = [f"{path.parent.name}.{path.stem}" for path in PROGRAMS]
    assert sorted(named) == sorted(programs)


def test_each_demo_of_the_readme_exists() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    command = r"--directory (\S+) python -m (\w+)\.(\w+)"
    named = {
        ROOT / folder / package / f"{module}.py"
        for folder, package, module in re.findall(command, readme)
    }

    assert named <= PROGRAMS
    assert len(named) == len({demo.parent for demo in PROGRAMS})
