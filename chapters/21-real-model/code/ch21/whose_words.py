"""Three conversations and two gates: ``python -m ch21.whose_words``."""

from __future__ import annotations

from ch21.gates import first_gate, second_gate
from ch21.models import CUSTOMER, STAND_IN
from ch21.play import Message

FIRST_DRAFT = STAND_IN.drafts[0] or ""
SIGN_IN = (
    Message("customer", CUSTOMER[0]),
    Message("us", FIRST_DRAFT),
    Message("customer", CUSTOMER[1]),
)
INVOICE = (
    Message("customer", "Where is my invoice?"),
    Message("us", "Please log in. You find it behind the login page."),
    Message("customer", "I do not see it there."),
)
BOTH = (
    Message("customer", "I cannot log in, the login page is empty. And my invoice?"),
)


def main() -> None:
    asks = {
        "a sign-in, then release notes": SIGN_IN,
        "an invoice, twice": INVOICE,
        "both in one message": BOTH,
    }
    print(f"{'the customer asks about':<32}{'first gate':<13}repaired gate")
    for name, talk in asks.items():
        print(f"{name:<32}{first_gate(talk):<13}{second_gate(talk)}")


if __name__ == "__main__":
    main()
