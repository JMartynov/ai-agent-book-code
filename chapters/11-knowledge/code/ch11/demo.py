"""Two searches over the same articles: ``python -m ch11.demo``."""

from __future__ import annotations

from ch11 import search_v1, search_v2
from ch11.articles import ARTICLES, FORM, QUESTIONS
from ch11.baseline import hits
from ch11.store import build

TODAY = "2026-12-01"
PLAIN = "The export stops halfway"


def main() -> None:
    db = build(ARTICLES)

    def first(text: str) -> list[str]:
        return search_v1.search(db, text, "support")

    def second(text: str) -> list[str]:
        return search_v2.search(db, text, "support", TODAY)

    print("The web form")
    print("  first version searches for:", " ".join(search_v1.query_words(FORM)))
    print("  it finds:", first(FORM) or "nothing")
    print("  second version searches for:", " ".join(search_v2.query_words(FORM)))
    print("  it finds:", second(FORM) or "nothing")

    print(f'\n"{PLAIN}"')
    best = db.execute(search_v1.SEARCH, [search_v1.match(search_v1.query_words(PLAIN))])
    print("  best three of all articles:", [id for id, _, _ in best])
    print("  first version, after the filter:", first(PLAIN) or "nothing")
    print("  second version:", second(PLAIN) or "nothing")

    refund = second("refund period")
    print('\n"refund period"')
    print("  second version:", refund)
    for subject, values in search_v2.disagree(refund).items():
        print(f"  the articles disagree about the {subject}:", sorted(values))

    print(f"\n{len(QUESTIONS)} questions")
    for name, search in (("first", first), ("second", second)):
        counts = ", ".join(f"{n} {what}" for what, n in hits(search).most_common())
        print(f"  {name} version: {counts}")
    print('  "I cannot sign in" finds:', second("I cannot sign in") or "nothing")


if __name__ == "__main__":
    main()
