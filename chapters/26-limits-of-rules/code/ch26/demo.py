"""All runs of the chapter: ``python -m ch26.demo``."""

from __future__ import annotations

from ch26 import after, before, beside, compare


def main() -> None:
    for run in (before, beside, compare, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
