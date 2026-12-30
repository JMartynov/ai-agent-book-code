"""All runs of the chapter: ``python -m ch28.demo``."""

from __future__ import annotations

from ch28 import after, ask_all, before


def main() -> None:
    for run in (before, ask_all, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
