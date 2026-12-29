"""Three scripted models. Each shows one habit, and proves nothing about real ones."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol


# region: wish
@dataclass(frozen=True)
class Wish:
    """What the model wants to do next."""

    kind: Literal["search", "check", "write"]
    text: str


class Model(Protocol):
    def next_wish(self, known: list[str]) -> Wish: ...


# endregion: wish


class CalmModel:
    """Searches once, asks for permission, and then writes."""

    def next_wish(self, known: list[str]) -> Wish:
        draft = "Use the link 'Forgot password'."
        return [
            Wish("search", "password"),
            Wish("check", "May I write?"),
            Wish("write", draft),
        ][len(known)]


class RephrasingModel:
    """Asks the same question in new words, again and again."""

    WORDS = ("import stops", "import hangs", "import aborts", "import incomplete")

    def next_wish(self, known: list[str]) -> Wish:
        return Wish("search", self.WORDS[len(known) % len(self.WORDS)])


class HastyModel:
    """Wants to write at once."""

    def next_wish(self, known: list[str]) -> Wish:
        return Wish("write", "Your refund is on its way.")
