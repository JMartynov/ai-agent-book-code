"""What may change after the yes, one thing at a time: ``python -m ch24.changes``."""

from __future__ import annotations

from collections.abc import Callable

from .before import GOOD, OTHER, QUESTION
from .bound import VALID_SECONDS, Sender, approve, show
from .desk import Desk, Draft

KEY = b"only for this example"
THANKS = "It works now, thank you!"


def nothing(_draft: Draft, _desk: Desk) -> None:
    """The ordinary case."""


def another_draft(draft: Draft, _desk: Desk) -> None:
    draft.text = OTHER


def another_customer(_draft: Draft, desk: Desk) -> None:
    desk.customer = "Ben"


def a_message(_draft: Draft, desk: Desk) -> None:
    desk.entries.append(THANKS)


def a_message_in_the_gap(_draft: Draft, desk: Desk) -> None:
    desk.just_before = THANKS


def after(change: Callable[[Draft, Desk], None], seconds: float = 60) -> str:
    """Show, say yes, change one thing, and try to send."""
    draft, desk = Draft(GOOD), Desk(entries=[QUESTION])
    approval = approve(show(draft, desk), now=0, signing_key=KEY)
    change(draft, desk)
    return Sender(KEY).send(approval, draft, desk, now=seconds)


def main() -> None:
    rows = (
        ("nothing", after(nothing)),
        ("the draft", after(another_draft)),
        ("the customer of the ticket", after(another_customer)),
        ("the conversation", after(a_message)),
        ("the time: ten minutes later", after(nothing, VALID_SECONDS)),
        ("the conversation, very late", after(a_message_in_the_gap)),
    )
    print(f"{'what changes after the yes':<30}what the sender says")
    for name, result in rows:
        print(f"{name:<30}{result}")


if __name__ == "__main__":
    main()
