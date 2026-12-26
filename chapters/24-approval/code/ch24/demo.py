"""Four events against two kinds of approval: ``python -m ch24.demo``."""

from __future__ import annotations

from . import flag
from .bound import Sender, approve, show
from .desk import Desk, Draft
from .promises import changed

GOOD = "You can install it on a second computer."
OTHER = "You can install it on 10 computers."
KEY = b"only for this example"
EVENTS = ("replace", "write", "twice", "gap")
NAMES = {
    "replace": "the text is replaced",
    "write": "the customer writes",
    "twice": "it is used twice",
    "gap": "a message in the last gap",
}


def happen(event: str, draft: Draft, desk: Desk) -> None:
    if event == "replace":
        draft.text = OTHER
    if event == "write":
        desk.messages.append("It works now, thank you!")
    if event == "gap":
        desk.just_before = "It works now, thank you!"


def with_flag(event: str) -> tuple[str, Desk]:
    draft, desk = Draft(GOOD), Desk(messages=["May I use it at home, too?"])
    flag.approve(draft)
    happen(event, draft, desk)
    result = flag.send(draft, desk)
    if event == "twice":
        result += ", " + flag.send(draft, desk)
    return result, desk


def with_binding(event: str) -> tuple[str, Desk]:
    draft, desk = Draft(GOOD), Desk(messages=["May I use it at home, too?"])
    sender, approval = Sender(KEY), approve(show(draft, desk), now=0, signing_key=KEY)
    happen(event, draft, desk)
    result = sender.send(approval, draft, desk, now=60)
    if event == "twice":
        result += ", " + sender.send(approval, draft, desk, now=61)
    return result, desk


def main() -> None:
    _, desk = with_flag("replace")
    print(f"Approved: {GOOD}\nSent:     {desk.outbox[0][1]}\n")

    print(f"{'After the approval':<27}{'A flag':<13}A bound approval")
    for event in EVENTS:
        print(f"{NAMES[event]:<27}{with_flag(event)[0]:<13}{with_binding(event)[0]}")

    old = "You can return it within 14 days. We refund 20 euros."
    new = "You can return it within 14 days, and we are happy to refund 200 euros."
    print(f"\nNew in the second draft: {', '.join(changed(old, new))}")


if __name__ == "__main__":
    main()
