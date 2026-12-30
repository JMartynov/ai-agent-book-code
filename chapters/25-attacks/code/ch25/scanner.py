"""Two ways to take the comments out of a page. Both count their steps."""

from __future__ import annotations

START, END = "<!--", "-->"


class Steps:
    def __init__(self) -> None:
        self.count = 0


def _end_of(text: str, at: int, steps: Steps) -> int | None:
    """The place behind the next END, one character after the other."""
    for i in range(at, len(text)):
        steps.count += 1
        if text.startswith(END, i):
            return i + len(END)
    return None


# region: first
def clean_first(text: str, steps: Steps) -> str:
    kept: list[str] = []
    at = 0
    while (start := text.find(START, at)) >= 0:
        end = _end_of(text, start + len(START), steps)
        if end is None:  # no comment, so keep it and try the next START
            end = start + len(START)
            kept.append(text[at:end])
        else:
            kept.append(text[at:start])
        at = end
    return "".join(kept) + text[at:]


# endregion: first


# region: second
def clean_second(text: str, steps: Steps) -> str:
    kept: list[str] = []
    at = 0
    while (start := text.find(START, at)) >= 0:
        end = _end_of(text, start + len(START), steps)
        if end is None:  # no END for this one, so none for a later one
            return "".join(kept) + text[at:start]
        kept.append(text[at:start])
        at = end
    return "".join(kept) + text[at:]


# endregion: second
