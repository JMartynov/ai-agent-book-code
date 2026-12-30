"""A yes for one text, and another text goes out: ``python -m ch24.before``."""

from __future__ import annotations

from . import flag
from .desk import Desk, Draft

QUESTION = "May I install it on a second computer?"
GOOD = "You can install it on a second computer."
OTHER = "You can install it on 10 computers."
NOTE = "This customer has 10 computers."


def main() -> None:
    draft, desk = Draft(GOOD), Desk(entries=[QUESTION])
    print(f"10:02  a colleague reads and says yes:\n       {draft.text}")
    flag.approve(draft)

    print(f"10:03  another colleague writes a note:\n       {NOTE}")
    desk.entries.append(NOTE)
    draft.text = OTHER  # the note has started a new run of the agent

    print(f"10:05  the program sends all approved drafts: {flag.send(draft, desk)}")
    print(f"       {desk.outbox[0][1]}")


if __name__ == "__main__":
    main()
