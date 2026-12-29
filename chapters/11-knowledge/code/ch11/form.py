"""What does the search receive from a web form? ``python -m ch11.form``."""

from __future__ import annotations

from ch11 import search_v1, search_v2
from ch11.articles import ARTICLES, FORM
from ch11.store import build

TODAY = "2026-12-01"


def show(title: str, words: list[str]) -> None:
    found = search_v2.find(build(ARTICLES), words, "Mara", TODAY)
    print(title)
    print(f"  {' '.join(words)}")
    print(f"  found: {', '.join(found) or 'nothing'}")


def main() -> None:
    print("The ticket:")
    for line in FORM.splitlines():
        print(f"  {line}")
    show("The first eight words:", search_v1.query_words(FORM))
    show("The words of the description:", search_v2.query_words(FORM))


if __name__ == "__main__":
    main()
