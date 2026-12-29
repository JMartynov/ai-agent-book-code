"""Third version: record, send once, and then only search."""

from __future__ import annotations

from ch12.clock import WAITS, Clock
from ch12.helpdesk import Helpdesk, Refused
from ch12.ledger import Entry, Ledger, State


# region: write
def write_once(
    step: str, text: str, desk: Helpdesk, ledger: Ledger, clock: Clock
) -> State:
    entry = ledger.get(step)
    if entry and entry.state in (State.DONE, State.ASK_A_PERSON):
        return entry.state
    if entry and entry.state in (State.PENDING, State.UNKNOWN):
        return settle(entry, desk, clock)
    entry = ledger.start(step)  # now the state is "pending"
    try:
        desk.add_note(text, entry.mark)
        entry.state = State.DONE
    except Refused:
        entry.state = State.FAILED
    except Exception:
        entry.state = State.UNKNOWN
        return settle(entry, desk, clock)
    return entry.state


# endregion: write


# region: settle
def settle(entry: Entry, desk: Helpdesk, clock: Clock) -> State:
    """Searches. It never sends."""
    absent = False
    for seconds in WAITS:
        clock.wait(seconds)
        try:
            if desk.find_note(entry.mark):
                entry.state = State.DONE
                return entry.state
            absent = True
        except Exception:  # a failed search proves nothing
            absent = False
    gone = absent and desk.stops_at_timeout
    entry.state = State.FAILED if gone else State.ASK_A_PERSON
    return entry.state


# endregion: settle
