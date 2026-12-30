"""The same Tuesday, with a yes that names what was read: ``python -m ch24.after``."""

from __future__ import annotations

from .before import GOOD, NOTE, OTHER, QUESTION
from .bound import Sender, approve, show
from .desk import Desk, Draft

KEY = b"only for this example"
BOTH = f"{GOOD} For all 10, you need more licences."
MINUTE = 60.0


def main() -> None:
    draft, desk, sender = Draft(GOOD), Desk(entries=[QUESTION]), Sender(KEY)
    print(f"10:02  yes to: {draft.text}")
    first = approve(show(draft, desk), now=0, signing_key=KEY)

    desk.entries.append(NOTE)
    draft.text = OTHER
    print(f"10:05  {sender.send(first, draft, desk, now=3 * MINUTE)}")

    print(f"10:09  the colleague reads: {draft.text}")
    draft.text = BOTH
    print(f"10:11  yes to: {draft.text}")
    second = approve(show(draft, desk), now=9 * MINUTE, signing_key=KEY)
    print(f"10:15  {sender.send(second, draft, desk, now=13 * MINUTE)}")
    print(f"10:20  {sender.send(second, draft, desk, now=18 * MINUTE)}")

    print("The customer reads:")
    for _, text in desk.outbox:
        print(f"  {text}")


if __name__ == "__main__":
    main()
