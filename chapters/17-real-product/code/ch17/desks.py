"""An emulator, and a stand-in for the real product in two versions."""

from __future__ import annotations


# region: desks
class Emulator:
    """What we believe about the product."""

    def __init__(self) -> None:
        self.notes: list[tuple[str, str]] = []

    def stored(self, text: str) -> str:
        return text

    def add_note(self, mark: str, text: str) -> None:
        self.notes.append((mark, self.stored(text)))

    def find_note(self, mark: str) -> str | None:
        found = [text for known, text in self.notes if known == mark]
        return found[-1] if found else None


class Product(Emulator):
    """What the product does: it drops most picture signs, without an error."""

    def stored(self, text: str) -> str:
        # most picture signs have a number from 0x10000 on
        return "".join(sign for sign in text if ord(sign) < 0x10000)


class OldProduct(Product):
    """The version before: it also cuts long texts."""

    def stored(self, text: str) -> str:
        return super().stored(text)[:200]


# endregion: desks
