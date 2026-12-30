"""All runs of the chapter: ``python -m ch17.demo``."""

from __future__ import annotations

from ch17 import after, ask_both, before, clean_up, next_version


def main() -> None:
    for run in (before, ask_both, next_version, clean_up, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
