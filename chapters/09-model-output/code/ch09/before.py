"""The first version and one invented article: ``python -m ch09.before``."""

from __future__ import annotations

from ch09.answers import ANSWERS, ARTICLES, TICKET
from ch09.first_agent import write


def main() -> None:
    notes: list[str] = []
    answer = ANSWERS["invented article"]
    write(answer, notes)
    print(f"The ticket:\n  {TICKET}")
    print("The model reads two articles:")
    for article in ARTICLES:
        print(f"  {article}")
    print(f"The model answers:\n  {answer}")
    print(f"Internal note:\n  {notes[0]}")


if __name__ == "__main__":
    main()
