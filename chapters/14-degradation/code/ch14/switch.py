"""Two switches in one small file. What nobody can read means "off"."""

from __future__ import annotations

import json
from pathlib import Path

from ch14.desk import Desk, NoDesk
from ch14.facts import Ticket


# region: switch
def is_on(name: str, path: Path) -> bool:
    try:
        settings = json.loads(path.read_text(encoding="utf-8"))
        return settings[name] is True
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        return False


# endregion: switch


# region: desk
class SwitchedDesk:
    """While writing is off, the agent has no helpdesk."""

    def __init__(self, desk: Desk, path: Path) -> None:
        self._desk, self._path = desk, path

    def read(self, id: str) -> Ticket:
        self._check()
        return self._desk.read(id)

    def add_note(self, id: str, text: str) -> None:
        self._check()
        self._desk.add_note(id, text)

    def _check(self) -> None:
        if not is_on("writing", self._path):
            raise NoDesk("writing is off")


# endregion: desk
