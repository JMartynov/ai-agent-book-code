"""A page that costs too much work: ``python -m ch25.slow``."""

from __future__ import annotations

from .growth import grows_too_fast, over_the_limit, steps_for
from .scanner import clean_first, clean_second


def main() -> None:
    print(f"{'characters':<12}{'first':>9}{'second':>9}")
    for size in (400, 800, 1600, 3200):
        first, second = steps_for(clean_first, size), steps_for(clean_second, size)
        print(f"{size:<12}{first:>9}{second:>9}")
    print("\nThe first cleaning, starting at 400 characters")
    print(f"  over the limit of 100,000 steps? {over_the_limit(clean_first, 400)}")
    print(f"  grows too fast?                  {grows_too_fast(clean_first, 400)}")


if __name__ == "__main__":
    main()
