"""All runs of the chapter: ``python -m ch22.demo``."""

from __future__ import annotations

from ch22 import after, ages, before, guard, missing, reasons


def main() -> None:
    for run in (before, reasons, missing, ages, guard, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
