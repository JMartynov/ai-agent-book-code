"""Chapter 12: write down, send once, and then only search.

Different from chapter 12: one search without waiting, and fewer states. If the search
fails, the error stops the work, and the next start searches again. The name of the step
is also the mark of the note.
"""

from __future__ import annotations

from contextlib import suppress
from enum import StrEnum

from .desk import FakeDesk


class Written(StrEnum):
    SENDING = "sending"
    DONE = "note written"
    ASK_A_PERSON = "nobody knows if there is a note"


Ledger = dict[str, Written]


def write_once(
    ledger: Ledger, step: str, desk: FakeDesk, ticket: str, text: str
) -> Written:
    if step not in ledger:
        ledger[step] = Written.SENDING
        with suppress(Exception):  # stored or not? the search below decides
            desk.add_note(ticket, text, mark=step)
            ledger[step] = Written.DONE
    if ledger[step] is Written.SENDING:
        found = desk.has_note(ticket, step)
        ledger[step] = Written.DONE if found else Written.ASK_A_PERSON
    return ledger[step]
