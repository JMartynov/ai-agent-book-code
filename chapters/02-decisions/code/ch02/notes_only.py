"""Guards decision D-003: the agent writes only internal notes.

It reads the names in one class. It does not see what an operation does, an operation
that is added while the program runs, or another class.
"""

from __future__ import annotations

from ch02.records import Record

# region: refusals
#: A new name in this list needs the yes of the owner of D-003.
AGREED = {"get", "add_internal_note"}


def refusals(desk: type, decision: Record) -> list[str]:
    operations = {name for name in dir(desk) if not name.startswith("_")}
    return [
        f"{desk.__name__} has a new operation: {name}\n"
        f"{decision.id}: {decision.title}\n"
        f"Why: {decision.why}\n"
        f"To change this decision, talk to {decision.owner}."
        for name in sorted(operations - AGREED)
    ]


# endregion: refusals
