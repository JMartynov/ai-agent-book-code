"""One test for each kind of failure."""

from __future__ import annotations

import random
import re
from collections.abc import Callable

from ch16.connector import Desk, add_note
from ch16.tools import Tools

Rule = Callable[[str], str]
# region: texts
PIECES = ["123456", "443", "Order", "late", " ", " ", ".", ",", "x"]


def random_texts(count: int, seed: int) -> list[str]:
    dice = random.Random(seed)  # noqa: S311
    sizes = [dice.randint(1, 6) for _ in range(count)]
    return ["".join(dice.choices(PIECES, k=size)) for size in sizes]


def difference(old: Rule, new: Rule, texts: list[str]) -> str | None:
    found = [text for text in texts if old(text) != new(text)]
    return min(found, key=len, default=None)


# endregion: texts


def hits(rule: Rule, texts: list[str]) -> int:
    return sum(rule(text) != text for text in texts)


# region: always
def leak(rule: Rule, texts: list[str]) -> str | None:
    """The shortest text in which a number stays visible."""
    found = [text for text in texts if re.search(r"[0-9]{6}", rule(text))]
    return min(found, key=len, default=None)


def damage(rule: Rule, texts: list[str]) -> str | None:
    """The shortest text that loses more than its order numbers."""
    found = [text for text in texts if rest(rule(text)) != rest(text)]
    return min(found, key=len, default=None)


def rest(text: str) -> str:
    return re.sub(r"\[order\]|[0-9]{6,}", "", text)


# endregion: always


# region: connector
def notes_after_a_lost_answer() -> int:
    desk = Desk(answers_to_lose=1)
    add_note(desk, "Hello")
    return len(desk.notes)


# endregion: connector


# region: tools
def changed_tools(saved: Tools, now: Tools) -> list[str]:
    names = sorted(saved.keys() | now.keys())
    return [name for name in names if saved.get(name) != now.get(name)]


# endregion: tools
