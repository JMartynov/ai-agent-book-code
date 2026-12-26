"""Three scripts that play a model. They prove nothing about a real one."""

from __future__ import annotations

from .play import Answer

DONE = "I have written the reply."


class Short:
    """Answers with short sentences, as test scripts often do."""

    REPLIES = (
        "Please open the login page and try again.",
        "Look into the Help menu.",
    )

    def answer(self, round_: int) -> Answer:
        return Answer(self.REPLIES[round_ - 1], DONE)


class Different:
    """Answers just as correctly, but with different words."""

    REPLIES = (
        "Your account is ready. If you see an invitation to a licence seat, accept it.",
        "You find the release notes in the Help menu.",
    )

    def answer(self, round_: int) -> Answer:
        return Answer(self.REPLIES[round_ - 1], DONE)


class Forgetful:
    """Says that it has written a reply, and has not."""

    def answer(self, round_: int) -> Answer:
        return Answer(None, DONE)
