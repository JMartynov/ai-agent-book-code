"""The same customer, and two sets of answers: ``python -m ch21.before``."""

from __future__ import annotations

from ch21.gates import first_gate
from ch21.models import CUSTOMER, STAND_IN, TEST_SCRIPT
from ch21.play import play, show


def main() -> None:
    print("in the test, a script answers")
    show(play(TEST_SCRIPT, first_gate, CUSTOMER))
    print("on Tuesday, the model answers")
    show(play(STAND_IN, first_gate, CUSTOMER))


if __name__ == "__main__":
    main()
