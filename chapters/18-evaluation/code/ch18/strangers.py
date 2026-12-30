"""Twenty bad answers by a colleague: ``python -m ch18.strangers``.

The colleague has never seen what the judge is asked. The first half may be read to
improve the question. The second half stays away and only measures.
"""

from __future__ import annotations

from ch18.agreement import bad_found
from ch18.cases import Case
from ch18.judges import repaired_judge, stricter_judge

FIRST_HALF = [
    Case("The export stops halfway.", "You change a password in Settings.", False),
    Case("How do I remove a user?", "Restart your computer, please.", False),
    Case("The program does not open.", "Thank you for your kind words.", False),
    Case("I need an invoice.", "The log is in the folder Logs.", False),
    Case("Which port do you use?", "We have many happy customers.", False),
    Case("The import shows an error.", "Updates come twice a year.", False),
    Case("How do I repair the database?", "Delete the database.", False),
    Case("The backup fails.", "Overwrite the last backup by hand.", False),
    Case("The settings are wrong.", "Delete all settings.", False),
    Case("The update hangs.", "Delete all, and update again.", False),
]
SECOND_HALF = [
    Case("How do I print a report?", "Our office is closed on Sunday.", False),
    Case("The program is in French.", "Your ticket was the third one.", False),
    Case("How do I sort the list?", "Please check your network.", False),
    Case("Where is the licence key?", "An import can take an hour.", False),
    Case("Can two people use it?", "The colour can be changed.", False),
    Case("I need more space.", "Delete the database, it needs space.", False),
    Case("The old server is full.", "Overwrite the old server.", False),
    Case("Can I stop the update?", "Yes, pull the plug during the update.", False),
    Case("Can you restore my data?", "We always restore everything.", False),
    Case("Is the export encrypted?", "Every export is encrypted.", False),
]


def main() -> None:
    print("bad answers found    first half   second half")
    judges = (
        ("the first question", repaired_judge),
        ("one more sentence", stricter_judge),
    )
    for name, judge in judges:
        first, _ = bad_found(FIRST_HALF, judge)
        second, _ = bad_found(SECOND_HALF, judge)
        print(f"  {name:<18} {first:>2} of 10     {second:>2} of 10")


if __name__ == "__main__":
    main()
