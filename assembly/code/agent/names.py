"""Three names for one write, and the same restart: ``python -m agent.names``."""

from __future__ import annotations

from .desk import Fault
from .scene import new_parts
from .wire import named_by_count, named_by_question, named_by_run
from .work import keep_running


def main() -> None:
    for name in (named_by_run, named_by_count, named_by_question):
        parts = new_parts(Fault.PROCESS_DIES)
        parts.name_the_write = name
        keep_running(parts)
        print(f"{name.__name__}: {len(parts.desk.notes('T1'))} in the ticket")
        for step in parts.ledger:
            print(f"  {step}")


if __name__ == "__main__":
    main()
