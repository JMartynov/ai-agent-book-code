"""One example for each part, and all of them pass."""

from __future__ import annotations

from ch16.connector import Desk, add_note
from ch16.rule import new_mask
from ch16.tools import NOW


# region: examples
def rule_works() -> bool:
    return new_mask("Order 123456 is late") == "Order [order] is late"


def connector_works() -> bool:
    return add_note(Desk(), "Hello") == "done"


def tools_work() -> bool:
    return "add_note(ticket_id, text)" in NOW


# endregion: examples
