"""Four green examples, and a ticket on Monday: ``python -m ch16.before``."""

from __future__ import annotations

from ch16.example_tests import EXAMPLES
from ch16.rule import new_mask

TICKET = "My order is 123456. Where is my licence?"


def main() -> None:
    print("The tests of the new rule:")
    for text, expected in EXAMPLES.items():
        print(f"  {'green' if new_mask(text) == expected else 'RED':<5}  {text}")
    print("A ticket on Monday:")
    print(f"  the customer writes: {TICKET}")
    print(f"  the model reads:     {new_mask(TICKET)}")


if __name__ == "__main__":
    main()
