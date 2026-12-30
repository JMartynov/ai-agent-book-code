"""All runs of the chapter: ``python -m ch23.demo``."""

from __future__ import annotations

from ch23 import after, before, chances, no_answer


def main() -> None:
    for run in (before, chances, no_answer, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
