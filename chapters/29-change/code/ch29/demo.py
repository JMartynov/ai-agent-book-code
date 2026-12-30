"""All runs of the chapter: ``python -m ch29.demo``."""

from __future__ import annotations

from ch29 import after, before, differ


def main() -> None:
    for run in (before, differ, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
