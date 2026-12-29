"""All runs of the chapter: ``python -m ch10.demo``."""

from __future__ import annotations

from ch10 import after, before, speakers
from ch10.policy import decide
from ch10.subjects import scan_signals
from ch10.tickets import CHANGE


def main() -> None:
    print("A RULE THAT BELIEVES THE CUSTOMER")
    before.main()
    print("\nA REQUEST AT THE END OF A LONG TEXT")
    action, reasons = decide(scan_signals("Hello. " * 40 + CHANGE))
    print(f"  {action}: {', '.join(reasons)}")
    print("\nTHE SAME WORDS FROM TWO SPEAKERS")
    speakers.main()
    print("\nONLY THE RECORD SAYS YES")
    after.main()


if __name__ == "__main__":
    main()
