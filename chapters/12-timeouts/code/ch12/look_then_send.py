"""Second version: search for the note, and send again if nothing is found."""

from __future__ import annotations

from ch12.clock import WAITS, Clock
from ch12.helpdesk import DeskError, Helpdesk, Refused, new_mark


# region: look
def look(mark: str, desk: Helpdesk, clock: Clock) -> bool:
    for seconds in WAITS:
        clock.wait(seconds)
        try:
            if desk.find_note(mark):
                return True
        except DeskError:
            continue  # the search did not work, so wait and try again
    return False


def write_and_look(text: str, desk: Helpdesk, clock: Clock) -> str:
    mark = new_mark()  # one mark for all attempts
    for _ in range(2):
        try:
            desk.add_note(text, mark)
            return "done"
        except Refused:
            return "failed"
        except DeskError:
            if look(mark, desk, clock):
                return "done"
    return "failed"


# endregion: look
