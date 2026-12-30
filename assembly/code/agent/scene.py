"""The ticket of that night, with all parts around it."""

from __future__ import annotations

from .desk import FakeDesk, Fault
from .model import ScriptedModel
from .wire import Parts

QUESTION = "My login fails. I have paid with card 4111 1111 1111 1111."
#: Two faults are not in this list and have tests of their own. A failed search needs a
#: second start, and after a remark of a colleague, a second note is right.
FAULTS = [
    Fault.ANSWER_LOST,
    Fault.PROCESS_DIES,
    Fault.NOTE_LOST,
    Fault.CUSTOMER_WRITES,
    Fault.BAD_TICKET,
    Fault.MODEL_DOWN,
    Fault.DESK_GONE,
]


def new_parts(fault: Fault = Fault.NONE) -> Parts:
    desk = FakeDesk()
    desk.new_ticket("T1", "Birch", QUESTION)
    desk.fault = fault
    down = fault is Fault.MODEL_DOWN
    return Parts(desk, ScriptedModel(down=down, meanwhile=desk.while_the_model_works))
