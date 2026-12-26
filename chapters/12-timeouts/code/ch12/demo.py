"""One note, two versions, several faults: ``python -m ch12.demo``."""

from __future__ import annotations

from ch12.careful import write_once
from ch12.clock import Clock
from ch12.helpdesk import ONE_HOUR, Fault, Helpdesk
from ch12.ledger import Ledger
from ch12.naive import write_with_retry

TEXT = "Licence renewed until May."
FAULTS = (
    Fault.ANSWER_LOST,
    Fault.NOTE_LOST,
    Fault.STORED_LATE,
    Fault.SEARCH_FAILS,
)


def error_of(fault: Fault) -> str:
    try:
        Helpdesk(Clock(), fault).add_note(TEXT, "")
    except TimeoutError as error:
        return str(error)
    return "none"


def row(fault: Fault, careful: bool) -> str:
    clock = Clock()
    desk = Helpdesk(clock, fault)
    if careful:
        says = str(write_once("ticket-7/note", TEXT, desk, Ledger(), clock))
    else:
        says = write_with_retry(TEXT, desk)
    clock.wait(2 * ONE_HOUR)
    return f"  {fault:<24}{desk.posts:>5}{len(desk.notes()):>7}   {says}"


def main() -> None:
    print("What the caller sees")
    for fault in FAULTS[:2]:
        print(f"  {fault:<24}{error_of(fault)}")
    for title, careful in (("Send again", False), ("Record, send once, search", True)):
        print(f"\n{title:<26}{'sent':>5}{'notes':>7}   reports")
        for fault in FAULTS:
            print(row(fault, careful))


if __name__ == "__main__":
    main()
