"""All runs of the chapter: ``python -m ch18.demo``."""

from __future__ import annotations

from ch18 import after, before, repeats, strangers, two_counts


def main() -> None:
    for run in (before, two_counts, strangers, repeats, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
