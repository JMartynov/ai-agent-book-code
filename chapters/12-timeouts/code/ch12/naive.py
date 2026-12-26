"""First version: a timeout is an error, and an error is tried again."""

from __future__ import annotations

from ch12.helpdesk import Helpdesk


# region: retry
def write_with_retry(text: str, desk: Helpdesk, attempts: int = 2) -> str:
    for _ in range(attempts):
        try:
            desk.add_note(text, mark="")
            return "done"
        except TimeoutError:
            continue
    return "failed"


# endregion: retry
