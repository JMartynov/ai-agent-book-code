"""Scripts that play a model. No real model takes part in this example.

They show what a gate does with different words. They prove nothing about what a real
model says, or how often.
"""

from __future__ import annotations

from ch21.play import Answer, Request

CUSTOMER = (
    "I cannot log in since this morning.",
    "Thank you, that worked! Where do I find the release notes?",
)


class Script:
    """Gives prepared drafts, one for each message of the customer."""

    def __init__(self, *drafts: str | None) -> None:
        self.drafts = drafts

    def answer(self, request: Request) -> Answer:
        asked = [m for m in request.conversation if m.who == "customer"]
        return Answer(self.drafts[len(asked) - 1])


#: Short sentences, as the author of a test writes them.
TEST_SCRIPT = Script(
    "Open the login page and try again.",
    "Look into the Help menu.",
)
#: Just as right, in other words. It stands for a real model.
STAND_IN = Script(
    "Sign in again, and accept the invitation to your licence seat.",
    "You find the release notes in the Help menu.",
)
#: Says that it has written a draft, and has not.
FORGETFUL = Script(None, None)
