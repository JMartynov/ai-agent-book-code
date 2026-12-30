"""All runs of the chapter: ``python -m ch24.demo``."""

from __future__ import annotations

from ch24 import after, before, changes


def main() -> None:
    for run in (before, changes, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
