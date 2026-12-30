"""All runs of the chapter: ``python -m ch25.demo``."""

from __future__ import annotations

from ch25 import after, before, slow, without


def main() -> None:
    for run in (before, without, slow, after):
        print(f"== {run.__name__} ==")
        run.main()


if __name__ == "__main__":
    main()
