"""Two invented helpdesks with one ticket each, before and after the repair."""

from __future__ import annotations

import hashlib

from .contract import Capabilities


class FirstDesk:
    """Each write changes the version. Opening the ticket does not."""

    capabilities = Capabilities()

    def __init__(self) -> None:
        self._fields = {"status": "open"}
        self._note = ""
        self._writes = 0

    def version(self) -> str:
        return str(self._writes)

    def add_note(self, text: str) -> None:
        self._note = text
        self._writes += 1

    def note(self) -> str:
        return self._note

    def set_field(self, name: str, value: str) -> bool:
        if name in self._fields:
            self._fields[name] = value
            self._writes += 1
        return True

    def field(self, name: str) -> str | None:
        return self._fields.get(name)

    def is_opened(self) -> None:
        pass


class RepairedFirstDesk(FirstDesk):
    def set_field(self, name: str, value: str) -> bool:
        return name in self._fields and super().set_field(name, value)


class SecondDesk:
    """Opening the ticket changes its time. Some characters disappear."""

    capabilities = Capabilities()

    def __init__(self) -> None:
        self._fields = {"status": "open"}
        self._note = ""
        self._time = 0

    def version(self) -> str:
        return str(self._time)

    def add_note(self, text: str) -> None:
        self._note = "".join(sign for sign in text if sign not in "✔✘")

    def note(self) -> str:
        return self._note

    def set_field(self, name: str, value: str) -> bool:
        if name not in self._fields:
            return False
        self._fields[name] = value
        self._time += 1
        return True

    def field(self, name: str) -> str | None:
        return self._fields.get(name)

    def is_opened(self) -> None:
        self._time += 1


# region: repaired
class RepairedSecondDesk(SecondDesk):
    capabilities = Capabilities(loses=frozenset("✔✘"))

    def version(self) -> str:
        content = repr((sorted(self._fields.items()), self._note))
        return hashlib.sha256(content.encode()).hexdigest()


# endregion: repaired
