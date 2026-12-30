"""An emulator, and two stand-ins for the real product.

No real helpdesk is used here. ``Product`` plays the real one, and its differences
are built in. So this file proves nothing about any helpdesk.
"""

from __future__ import annotations

from typing import Protocol


class Desk(Protocol):
    def add_note(self, mark: str, text: str) -> None: ...

    def find_note(self, mark: str) -> str | None: ...


# region: emulator
class Emulator:
    """What we believe about the helpdesk."""

    def __init__(self) -> None:
        self.notes: list[tuple[str, str]] = []

    def stored(self, text: str) -> str:
        return text

    def add_note(self, mark: str, text: str) -> None:
        self.notes.append((mark, self.stored(text)))

    def find_note(self, mark: str) -> str | None:
        found = [text for known, text in self.notes if known == mark]
        return found[-1] if found else None


# endregion: emulator


# region: product
class Product(Emulator):
    """Plays the real helpdesk. It changes a text, and gives no error."""

    def stored(self, text: str) -> str:
        # most emoji have a number from 0x10000 on
        return "".join(sign for sign in text if ord(sign) < 0x10000).rstrip()


class NextProduct(Product):
    """The next version of the helpdesk: it also cuts long texts."""

    def stored(self, text: str) -> str:
        return super().stored(text)[:200]


# endregion: product


# region: taught
class TaughtEmulator(Emulator):
    """Has learned from the real helpdesk that emoji disappear."""

    def stored(self, text: str) -> str:
        return "".join(sign for sign in text if ord(sign) < 0x10000)


# endregion: taught
