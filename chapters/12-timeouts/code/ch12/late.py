"""The second version and two faults: ``python -m ch12.late``."""

from __future__ import annotations

from ch12.before import TEXT
from ch12.clock import Clock
from ch12.helpdesk import ONE_HOUR, Fault, Helpdesk
from ch12.look_then_send import write_and_look


def main() -> None:
    for fault in (Fault.ANSWER_LOST, Fault.STORED_LATE):
        clock = Clock()
        desk = Helpdesk(clock, fault)
        says = write_and_look(TEXT, desk, clock)
        print(f"{fault}:")
        print(f"  the agent reports: {says}, after {clock.now} seconds")
        print(f"  notes at this moment: {len(desk.notes())}")
        clock.wait(ONE_HOUR)
        print(f"  notes an hour later:  {len(desk.notes())}")


if __name__ == "__main__":
    main()
