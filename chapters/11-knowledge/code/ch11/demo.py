"""All runs of the chapter: ``python -m ch11.demo``."""

from __future__ import annotations

from ch11 import after, baseline, before, form
from ch11.articles import ARTICLES
from ch11.search_v2 import disagree, search
from ch11.store import build


def main() -> None:
    print("THE FILTER COMES TOO LATE")
    before.main()
    print("\nWHAT THE SEARCH RECEIVES")
    form.main()
    print("\nBEFORE AND AFTER")
    after.main()
    print("\nTHE COUNT")
    baseline.main()
    print("\nTWO ARTICLES THAT DISAGREE")
    found = search(build(ARTICLES), "refund period", "Mara", after.TODAY)
    print(f"  found: {', '.join(found)}")
    for subject, values in disagree(found).items():
        print(f"  {subject}: {' or '.join(sorted(values))}")


if __name__ == "__main__":
    main()
