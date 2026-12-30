"""All runs of the chapter: ``python -m ch16.demo``."""

from __future__ import annotations

from ch16 import after, always, before, break_it, compare, others


def main() -> None:
    for run in (before, compare, always, others, break_it, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
