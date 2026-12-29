"""The second version and five tickets: ``python -m ch11.after``."""

from __future__ import annotations

from ch11.articles import ARTICLES, FORM, QUESTIONS
from ch11.search_v1 import search as first
from ch11.search_v2 import search as second
from ch11.store import build

TODAY = "2026-12-01"


def main() -> None:
    db = build(ARTICLES)
    for text, _ in QUESTIONS:
        before = first(db, text, "Mara")
        after = second(db, text, "Mara", TODAY)
        print(text.replace("\n", " / ") if text != FORM else "The same in a web form")
        print(f"  before: {', '.join(before) or 'nothing'}")
        print(f"  after:  {', '.join(after) or 'nothing'}")


if __name__ == "__main__":
    main()
