"""Two ways to stop at a budget: ``python -m ch27.demo``."""

from __future__ import annotations

from . import careful_run, naive_run
from .budget import Budget
from .service import WORST_CASE, FakeService

TASKS = {"letters": 3, "import": 8, "report": 2}
LIMIT = 10


def main() -> None:
    print(f"Limit: {LIMIT} units. A call costs 2, and never more than {WORST_CASE}.")

    print("\nFirst version")
    service = FakeService()
    naive_run.run(TASKS, service, LIMIT)
    print(f"  calls at the end: {service.calls}, units: {2 * service.calls}")

    print("\nSecond version")
    service = FakeService()
    progress = careful_run.Progress(careful_run.identity(TASKS, "model-a"))
    budget = Budget(LIMIT)
    result = careful_run.run(TASKS, "model-a", service, [budget], progress)
    print(f"  {result}, calls: {service.calls}, units: {budget.spent}")

    budget = Budget(24)
    result = careful_run.run(TASKS, "model-a", service, [budget], progress)
    print(f"  with a new budget: {result}, calls in total: {service.calls}")


if __name__ == "__main__":
    main()
