"""Two ways to look for a value in a source: ``python -m ch09.values``."""

from __future__ import annotations

from ch09.answers import ARTICLES
from ch09.checks import missing, missing_loose

SOURCE = "\n".join(ARTICLES)


def main() -> None:
    print("value   somewhere in the text  as a whole value")
    for value in ("KB-77", "KB-1", "KB-12"):
        loose = "missing" if missing_loose(value, SOURCE) else "found"
        whole = "missing" if missing(value, SOURCE) else "found"
        print(f"{value:<8}{loose:<23}{whole}")


if __name__ == "__main__":
    main()
