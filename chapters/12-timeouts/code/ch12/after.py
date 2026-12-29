"""Three versions and four faults: ``python -m ch12.after``."""

from __future__ import annotations

from ch12.before import TEXT
from ch12.careful import write_once
from ch12.clock import Clock
from ch12.helpdesk import ONE_HOUR, Crash, Fault, Helpdesk
from ch12.ledger import Ledger
from ch12.look_then_send import write_and_look
from ch12.naive import write_with_retry

FAULTS = (
    Fault.ANSWER_LOST,
    Fault.STORED_LATE,
    Fault.CRASH,
    Fault.NOTE_LOST,
)
VERSIONS = ("send again", "look, send again", "record, look, ask")


def write(version: str, desk: Helpdesk, clock: Clock, ledger: Ledger) -> str:
    if version == "send again":
        return write_with_retry(TEXT, desk)
    if version == "look, send again":
        return write_and_look(TEXT, desk, clock)
    return str(write_once("ticket-7/note", TEXT, desk, ledger, clock))


def report(version: str, desk: Helpdesk, clock: Clock) -> str:
    ledger = Ledger()  # stands for a table that survives the crash
    try:
        return write(version, desk, clock, ledger)
    except Crash:  # somebody starts the agent again, with the same ticket
        return write(version, desk, clock, ledger)


def main() -> None:
    for fault in FAULTS:
        print(fault)
        for version in VERSIONS:
            clock = Clock()
            desk = Helpdesk(clock, fault)
            says = report(version, desk, clock)
            clock.wait(2 * ONE_HOUR)
            print(f"  {version:<19}{len(desk.notes())} in the ticket, {says}")


if __name__ == "__main__":
    main()
