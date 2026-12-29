"""The first version: an answer that can be read becomes a note."""

from __future__ import annotations

import json


# region: write
def write(answer: str, notes: list[str]) -> None:
    given = json.loads(answer)
    notes.append(given["text"])


# endregion: write
