"""Many small runs in one night: ``python -m ch27.night``."""

from __future__ import annotations

from .budget import Budget
from .careful_run import Progress, identity, run
from .service import FakeService

TICKET = {"answer": 4}  # one ticket needs four calls
FOR_EACH_RUN = 10


def night(tickets: int, day: Budget | None) -> tuple[int, int]:
    """Returns the tickets that got an answer, and the units of all runs."""
    service = FakeService()
    answered = 0
    for _ in range(tickets):
        budgets = [Budget(FOR_EACH_RUN)] + ([day] if day else [])
        progress = Progress(identity(TICKET, "model-a"))
        if run(TICKET, "model-a", service, budgets, progress) == "finished":
            answered += 1
    return answered, 2 * service.calls


def main() -> None:
    tickets = 2000
    print(f"{tickets} tickets, at most {FOR_EACH_RUN} units for each")
    print("limit for the day   units   answered   for a person")
    for text, day in (("none", None), ("500 units", Budget(500))):
        answered, units = night(tickets, day)
        print(f"{text:<17}{units:>8}{answered:>11}{tickets - answered:>15}")


if __name__ == "__main__":
    main()
