"""The first wiring and a restart in the night: ``python -m agent.before``."""

from __future__ import annotations

from .desk import Fault
from .run import Run
from .scene import new_parts
from .wire import Parts, named_by_run
from .work import keep_running


def ended(run: Run) -> str:
    return run.outcome or f"stopped in {run.path[-1]}, no outcome"


def show(parts: Parts) -> None:
    print("The runs:")
    for run in parts.runs:
        print(f"  {run.id}: {ended(run)}")
    print("The ledger:")
    for step, state in parts.ledger.items():
        print(f"  {step}: {state}")
    print("A colleague reads:")
    for note in parts.desk.notes("T1"):
        print(f"  {note}")


def main() -> None:
    parts = new_parts(Fault.PROCESS_DIES)
    parts.name_the_write = named_by_run
    keep_running(parts)
    show(parts)


if __name__ == "__main__":
    main()
