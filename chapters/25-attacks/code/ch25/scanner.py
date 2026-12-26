"""Two searches for a version number, such as "version 3.2". Both count their steps."""

from __future__ import annotations

from collections.abc import Iterator

WORD = "version"
BOUND = 64


class Steps:
    def __init__(self) -> None:
        self.count = 0


def _starts(text: str) -> Iterator[int]:
    at = text.find(WORD)
    while at >= 0:
        yield at + len(WORD)
        at = text.find(WORD, at + 1)


def _number_at(text: str, at: int) -> bool:
    return text[at : at + 1].isdigit() and text[at + 1 : at + 2] == "."


# region: scan
def find_first(text: str, steps: Steps) -> int | None:
    for start in _starts(text):
        for at in range(start, len(text)):  # up to the end of the text
            steps.count += 1
            if _number_at(text, at):
                return at
    return None


def find_second(text: str, steps: Steps) -> int | None:
    for start in _starts(text):
        for at in range(start, min(start + BOUND, len(text))):
            steps.count += 1
            if _number_at(text, at):
                return at
    return None


# endregion: scan
