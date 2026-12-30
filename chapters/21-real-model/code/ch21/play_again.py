"""One run is saved and played again without a model: ``python -m ch21.play_again``."""

from __future__ import annotations

from dataclasses import replace

from ch21.gates import first_gate, second_gate
from ch21.models import CUSTOMER, STAND_IN
from ch21.play import SETUP, Gate, Model, Setup, play
from ch21.saved import NotSaved, Recorder, Replay


def drafts(model: Model, gate: Gate, setup: Setup = SETUP) -> str:
    try:
        result = play(model, gate, CUSTOMER, setup)
    except NotSaved as problem:
        return f"stopped: {problem}"
    return f"drafts: {sum(message.who == 'us' for message in result.stored)} of 2"


def main() -> None:
    run = Recorder(STAND_IN)
    print("the model answers, and the run is saved")
    print(f"  first gate     {drafts(run, first_gate)}")
    print("the saved run, without a model")
    print(f"  first gate     {drafts(Replay(run.saved), first_gate)}")
    print(f"  repaired gate  {drafts(Replay(run.saved), second_gate)}")
    print("the model answers only the new request")
    print(f"  repaired gate  {drafts(run, second_gate)}")
    print("the saved run, without a model")
    print(f"  repaired gate  {drafts(Replay(run.saved), second_gate)}")
    changed = replace(SETUP, prompt=f"{SETUP.prompt} Be friendly.")
    print(f"  a new prompt   {drafts(Replay(run.saved), second_gate, changed)}")


if __name__ == "__main__":
    main()
