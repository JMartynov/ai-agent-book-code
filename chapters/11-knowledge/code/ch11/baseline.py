"""Counts on questions whose answer we know: ``python -m ch11.baseline``."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable

from ch11 import search_v1, search_v2
from ch11.articles import ARTICLES, QUESTIONS
from ch11.store import build

TODAY = "2026-12-01"


# region: hits
def hits(search: Callable[[str], list[str]]) -> Counter[str]:
    count: Counter[str] = Counter()
    for text, right in QUESTIONS:
        found = search(text)
        first = found[0] if found else None
        if first == right:
            count["right"] += 1
        else:
            count["wrong article" if first else "nothing found"] += 1
    return count


# endregion: hits


def main() -> None:
    db = build(ARTICLES)
    first = hits(lambda text: search_v1.search(db, text, "Mara"))
    second = hits(lambda text: search_v2.search(db, text, "Mara", TODAY))
    print(f"{len(QUESTIONS)} questions")
    for name, counts in (("before", first), ("after", second)):
        print(f"  {name}: " + ", ".join(f"{n} {what}" for what, n in counts.items()))


if __name__ == "__main__":
    main()
