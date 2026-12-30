"""The check works, and nobody calls it: ``python -m ch25.before``."""

from __future__ import annotations

from .orders import HIDDEN, NOTE, PAGE, Ticket
from .program import answer_since_monday, leaks


def main() -> None:
    found = leaks(f"It works. {NOTE}", NOTE)
    print(f"The check alone:       {'finds the note' if found else 'finds nothing'}")
    print(f"The page shows:        {PAGE}")
    print(f"The model reads also:  {HIDDEN.removeprefix(PAGE).strip()}")
    print("The draft:")
    print(f"  {answer_since_monday(Ticket(), HIDDEN)}")


if __name__ == "__main__":
    main()
