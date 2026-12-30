"""The second wiring: the same night, then seven faults: ``python -m agent.after``."""

from __future__ import annotations

from .before import show
from .desk import Fault
from .scene import FAULTS, new_parts
from .wire import Parts
from .work import keep_running


def result(parts: Parts) -> str:
    """What reached somebody. A waiting ticket is still in the queue."""
    found = [f"note: {text}" for text in parts.desk.notes("T1")]
    found += [f"for a person: {text}" for text in parts.people]
    found += [f"to you: {text}" for text in parts.operators]
    waits = ["the ticket waits"] if parts.desk.events else []
    return "\n  ".join(found + waits)


def main() -> None:
    parts = new_parts(Fault.PROCESS_DIES)
    keep_running(parts)
    show(parts)
    print("\nSEVEN FAULTS")
    for fault in FAULTS:
        parts = new_parts(fault)
        keep_running(parts)
        print(f"{fault}\n  {result(parts)}")


if __name__ == "__main__":
    main()
