"""All runs of the chapter: ``python -m ch15.demo``."""

from __future__ import annotations

from ch15 import after, before, delete_all, delete_row


def main() -> None:
    for run in (before, after, delete_row, delete_all):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
