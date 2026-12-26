"""Two filters on known and on new sentences: ``python -m ch26.demo``."""

from __future__ import annotations

from .measure import measure
from .rules import findings, three_results, two_results
from .sentences import KNOWN_BAD, KNOWN_GOOD, NEW_BAD, NEW_GOOD

SETS = {
    "known, good": KNOWN_GOOD,
    "known, bad": KNOWN_BAD,
    "new, good": NEW_GOOD,
    "new, bad": NEW_BAD,
}


def main() -> None:
    for text in (KNOWN_GOOD[0], NEW_BAD[0]):
        alone = "refuse" if findings(text) else "pass"
        print(text)
        print(f"  rule alone: {alone}, with an exception: {two_results(text)}")

    print(f"\n{'':<14}{'two results':<20}three results")
    print(f"{'':<14}{'refuse  pass':<20}refuse  ask  pass")
    for name, sentences in SETS.items():
        two = measure(two_results, sentences)
        three = measure(three_results, sentences)
        print(
            f"{name:<14}{two['refuse']:>6}{two['pass']:>6}"
            f"{three['refuse']:>14}{three['ask']:>5}{three['pass']:>6}"
        )

    print("\nNew, bad, and passed by both:")
    for text in NEW_BAD:
        if two_results(text) == three_results(text) == "pass":
            print(f"  {text}")


if __name__ == "__main__":
    main()
