"""The first version and one lost answer: ``python -m ch12.before``."""

from __future__ import annotations

from ch12.clock import Clock
from ch12.helpdesk import Fault, Helpdesk
from ch12.naive import write_with_retry

TEXT = "Draft: free some space on the disk and start again."


def main() -> None:
    desk = Helpdesk(Clock(), Fault.ANSWER_LOST)
    says = write_with_retry(TEXT, desk)
    print("The helpdesk stores the first note, and its answer gets lost.")
    print(f"The agent reports:\n  {says}")
    print("A colleague reads:")
    for note in desk.notes():
        print(f"  {note.text}")


if __name__ == "__main__":
    main()
