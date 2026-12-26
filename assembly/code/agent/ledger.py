"""Chapter 12: write down, send once, and then only search.

Different from chapter 12: one search without waiting, and fewer states.
"""

from __future__ import annotations

from enum import StrEnum

from .desk import FakeDesk


class Written(StrEnum):
    SENDING = "sending"
    DONE = "note written"
    ASK_A_PERSON = "nobody knows if there is a note"


#: It stands for a table on disk. A crash of the program doesn't empty it.
Ledger = dict[str, Written]


def write_once(
    ledger: Ledger, step: str, desk: FakeDesk, ticket: str, text: str
) -> Written:
    if step not in ledger:
        ledger[step] = Written.SENDING
        try:
            desk.add_note(ticket, text, mark=step)
            ledger[step] = Written.DONE
        except TimeoutError:
            pass  # stored or not? the search below decides
    if ledger[step] is Written.SENDING:
        found = desk.has_note(ticket, step)
        ledger[step] = Written.DONE if found else Written.ASK_A_PERSON
    return ledger[step]
