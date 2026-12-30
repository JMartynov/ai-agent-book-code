"""Connectors for three invented helpdesks, before and after the new question.

The helpdesks are stand-ins, and what they lose is built in. This file proves nothing
about a real helpdesk.
"""

from __future__ import annotations

from .contract import Capabilities


class FakeHelpdesk:
    """One ticket in memory. Some signs disappear, and there is no error."""

    def __init__(self, drops: str = "", fields: tuple[str, ...] = ("status",)) -> None:
        self._drops = drops
        self.fields = dict.fromkeys(fields, "")
        self.note = ""

    def post(self, text: str) -> None:
        self.note = "".join(sign for sign in text if sign not in self._drops)


class Connector:
    """What the three connectors have in common."""

    def __init__(self, helpdesk: FakeHelpdesk) -> None:
        self._helpdesk = helpdesk

    def capabilities(self) -> Capabilities:
        return Capabilities()

    def add_note(self, text: str) -> None:
        self._helpdesk.post(text)

    def note(self) -> str:
        return self._helpdesk.note

    def set_field(self, name: str, value: str) -> bool:
        if name not in self._helpdesk.fields:
            return False
        self._helpdesk.fields[name] = value
        return True

    def field(self, name: str) -> str | None:
        return self._helpdesk.fields.get(name)


# region: alpha
class FirstAlphaDesk(Connector):
    """The helpdesk of Mara's team. Smiling faces disappear."""

    def __init__(self) -> None:
        super().__init__(FakeHelpdesk(drops="🙂", fields=("status", "tags")))
        self.log: list[str] = []

    def add_note(self, text: str) -> None:
        self._helpdesk.post(text)
        if self._helpdesk.note != text:
            self.log.append("stored, but changed")


# endregion: alpha


class FirstGammaDesk(Connector):
    """The helpdesk of the third team. It has no tags."""

    def __init__(self) -> None:
        super().__init__(FakeHelpdesk())

    def set_field(self, name: str, value: str) -> bool:
        if name in self._helpdesk.fields:
            self._helpdesk.fields[name] = value
        return True


class FirstDeltaDesk(Connector):
    """The new helpdesk of Ines's team. The two marks disappear."""

    def __init__(self) -> None:
        super().__init__(FakeHelpdesk(drops="✔✘"))


class AlphaDesk(FirstAlphaDesk):
    def capabilities(self) -> Capabilities:
        return Capabilities(loses=frozenset("🙂"))


class GammaDesk(FirstGammaDesk):
    def set_field(self, name: str, value: str) -> bool:
        return name in self._helpdesk.fields and super().set_field(name, value)


# region: delta
class DeltaDesk(FirstDeltaDesk):
    def capabilities(self) -> Capabilities:
        return Capabilities(loses=frozenset("✔✘"))


# endregion: delta
