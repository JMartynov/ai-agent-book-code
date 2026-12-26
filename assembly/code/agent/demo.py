"""One ticket, two ways to name a write, and six faults: ``python -m agent.demo``."""

from __future__ import annotations

from .desk import FakeDesk, Fault
from .model import ScriptedModel
from .wire import Parts, named_by_message, named_by_run
from .work import Report, work

QUESTION = "My login fails. My card is 4111 1111 1111 1111."
SHOWN = [fault for fault in Fault if fault is not Fault.NONE]


def new_parts(fault: Fault = Fault.NONE) -> Parts:
    desk = FakeDesk("alpha")
    desk.customer_writes("T1", QUESTION)
    desk.fault = fault
    down = fault is Fault.MODEL_DOWN
    return Parts(desk, ScriptedModel(down=down, meanwhile=desk.while_the_model_works))


def result(parts: Parts, report: Report) -> str:
    notes = parts.desk.notes("T1")
    if report.for_people:
        return f"{len(notes)} notes  to a person: {report.runs[-1].outcome}"
    return f"{len(notes)} note{' ' if len(notes) == 1 else 's'}  {notes[-1]}"


def main() -> None:
    parts = new_parts()
    report = work(parts)
    print("One ticket")
    print(f"  path:  {' > '.join(report.runs[0].path)}")
    print(f"  model: {parts.model.prompts[0].splitlines()[-2]}")
    print(f"  note:  {parts.desk.notes('T1')[0]}")

    print("\nThe program ends after the note is stored, and starts again")
    for title, name in (("run", named_by_run), ("message", named_by_message)):
        parts = new_parts(Fault.PROCESS_DIES)
        parts.name_the_write = name
        print(f"  write named by the {title:<9}{result(parts, work(parts))}")

    print("\nSix faults, writes named by the message")
    for fault in SHOWN:
        parts = new_parts(fault)
        print(f"  {fault:<43}{result(parts, work(parts))}")


if __name__ == "__main__":
    main()
