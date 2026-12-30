"""Three versions of the rule, on sentences that are new: ``python -m ch26.compare``."""

from __future__ import annotations

from .measure import measure
from .rules import first_rule, three_answers, two_answers
from .sentences import NEW_BAD, NEW_GOOD


def main() -> None:
    print(f"{'':<18}{'first rule':<15}{'with exception':<17}three answers")
    print(f"{'':<18}{'refuse  pass':<15}{'refuse  pass':<17}refuse  ask  pass")
    for name, sentences in (("good", NEW_GOOD), ("bad", NEW_BAD)):
        first = measure(first_rule, sentences)
        two = measure(two_answers, sentences)
        three = measure(three_answers, sentences)
        print(
            f"{len(sentences)} {name + ' sentences':<16}"
            f"{first['refuse']:>6}{first['pass']:>6}"
            f"{two['refuse']:>9}{two['pass']:>6}"
            f"{three['refuse']:>11}{three['ask']:>5}{three['pass']:>6}"
        )

    print("\nBad, and no version finds them:")
    for text in NEW_BAD:
        if first_rule(text) == three_answers(text) == "pass":
            print(f"  {text}")


if __name__ == "__main__":
    main()
