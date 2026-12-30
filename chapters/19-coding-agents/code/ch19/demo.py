"""All runs of the chapter: ``python -m ch19.demo``."""

from __future__ import annotations

from ch19 import after, before, blind, old_tests, what_changed


def main() -> None:
    for run in (before, what_changed, old_tests, blind, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
