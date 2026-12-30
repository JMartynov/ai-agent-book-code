"""All runs of the chapter: ``python -m ch30.demo``."""

from __future__ import annotations

from ch30 import after, before, review


def main() -> None:
    for run in (before, review, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
