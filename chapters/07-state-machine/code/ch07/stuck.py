"""The first program and a model that only searches: ``python -m ch07.stuck``."""

from __future__ import annotations

from ch07.before import scene
from ch07.model import RephrasingModel
from ch07.tickets import IMPORT


def main() -> None:
    scene(IMPORT, RephrasingModel())


if __name__ == "__main__":
    main()
