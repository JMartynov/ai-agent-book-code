"""All runs of the chapter: ``python -m ch27.demo``."""

from __future__ import annotations

from ch27 import after, before, night


def main() -> None:
    for run in (before, night, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
