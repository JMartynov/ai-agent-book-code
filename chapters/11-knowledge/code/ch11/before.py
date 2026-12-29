"""The first version and one ticket: ``python -m ch11.before``."""

from __future__ import annotations

from ch11.articles import ARTICLES, PLAIN
from ch11.search_v1 import best_three, search
from ch11.store import build


def main() -> None:
    db = build(ARTICLES)
    print(f"The ticket:\n  {PLAIN}")
    print("The best three of all articles:")
    for id, team, _ in best_three(db, PLAIN):
        print(f"  {id}, team {team}")
    found = search(db, PLAIN, "Mara")
    print(f"Left for the team of Mara:\n  {', '.join(found) or 'nothing'}")


if __name__ == "__main__":
    main()
