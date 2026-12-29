"""First version: every error is a failure, and a failure is tried again."""

from __future__ import annotations

from ch12.helpdesk import DeskError, Helpdesk, new_mark


# region: retry
def write_with_retry(text: str, desk: Helpdesk, attempts: int = 2) -> str:
    for _ in range(attempts):
        try:
            desk.add_note(text, mark=new_mark())
            return "done"
        except DeskError:  # it failed, so try again
            continue
    return "failed"


# endregion: retry
