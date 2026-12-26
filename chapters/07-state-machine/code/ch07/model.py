"""Three scripted models. Each shows one habit, and proves nothing about real ones."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol


@dataclass(frozen=True)
class Wish:
    """What the model wants to do next."""

    kind: Literal["search", "check", "write"]
    text: str


class Model(Protocol):
    def next_wish(self, known: list[str]) -> Wish: ...


class CalmModel:
    """Searches once, asks for permission, and then writes."""

    def next_wish(self, known: list[str]) -> Wish:
        draft = "Use the link 'Forgot password'."
        plan = [Wish("search", "password"), Wish("check", draft), Wish("write", draft)]
        return plan[len(known)]


class RephrasingModel:
    """Asks the same question in new words, again and again."""

    def next_wish(self, known: list[str]) -> Wish:
        return Wish("search", f"refund, attempt {len(known) + 1}")


class HastyModel:
    """Wants to write at once."""

    def next_wish(self, known: list[str]) -> Wish:
        return Wish("write", "Your refund is on its way.")
