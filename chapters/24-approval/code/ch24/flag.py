"""First version: the approval is a mark on the draft."""

from __future__ import annotations

from .desk import Desk, Draft


# region: flag
def approve(draft: Draft) -> None:
    draft.approved = True


def send(draft: Draft, desk: Desk) -> str:
    if not draft.approved:
        return "refused: not approved"
    desk.post(desk.customer, draft.text)
    return "sent"


# endregion: flag
