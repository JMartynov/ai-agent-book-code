"""All runs of the chapter: ``python -m ch21.demo``."""

from __future__ import annotations

from ch21 import after, before, play_again, whose_words


def main() -> None:
    for run in (before, whose_words, play_again, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
