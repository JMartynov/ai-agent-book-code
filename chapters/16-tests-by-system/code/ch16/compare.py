"""The old rule judges the new one, on random texts: ``python -m ch16.compare``."""

from __future__ import annotations

from ch16.fitting_tests import difference, hits, random_texts
from ch16.rule import new_mask, old_mask


def main() -> None:
    texts = random_texts(2_000, seed=16)
    print(f"three of {len(texts):,} texts: {', '.join(map(repr, texts[:3]))}")
    print(f"the old rule found a number in {hits(old_mask, texts)} of them")
    print(f"old and new differ for {difference(old_mask, new_mask, texts)!r}")


if __name__ == "__main__":
    main()
