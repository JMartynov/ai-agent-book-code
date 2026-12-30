"""Tests with examples, one part after the other. All of them pass."""

from __future__ import annotations

from collections.abc import Callable

from ch16.connector import Desk, add_note
from ch16.tools import NOW

# region: examples
EXAMPLES = {
    "Order 123456 is late": "Order [order] is late",
    "123456 is late": "[order] is late",
    "Please check 123456": "Please check [order]",
    "Is 123456 newer than 654321": "Is [order] newer than [order]",
}


def rule_works(rule: Callable[[str], str]) -> bool:
    return all(rule(text) == expected for text, expected in EXAMPLES.items())


# endregion: examples


def connector_works() -> bool:
    return add_note(Desk(), "Hello") == "done"


def tools_work() -> bool:
    return "write_note(topic, text)" in NOW
