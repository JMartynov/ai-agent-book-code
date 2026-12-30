"""All runs of the chapter: ``python -m ch20.demo``."""

from __future__ import annotations

from ch20 import after, before, compare


def main() -> None:
    for run in (before, compare, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
