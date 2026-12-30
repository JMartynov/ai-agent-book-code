"""The same week, with a real run on Monday: ``python -m ch21.after``."""

from __future__ import annotations

from ch21.gates import first_gate, second_gate
from ch21.models import CUSTOMER, STAND_IN
from ch21.play import play, show
from ch21.saved import Recorder, Replay


def main() -> None:
    run = Recorder(STAND_IN)
    print("Monday, the first real run")
    show(play(run, first_gate, CUSTOMER))
    print("Monday, once more with the repaired gate")
    show(play(run, second_gate, CUSTOMER))
    print("every day from now on, the saved run")
    show(play(Replay(run.saved), second_gate, CUSTOMER))


if __name__ == "__main__":
    main()
