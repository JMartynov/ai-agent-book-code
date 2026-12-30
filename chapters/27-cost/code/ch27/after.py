"""The same Friday, and the budget is asked first: ``python -m ch27.after``."""

from __future__ import annotations

from .before import LIMIT, TOPICS
from .budget import Budget
from .careful_run import Progress, identity, run
from .service import FakeService


def main() -> None:
    service = FakeService()
    progress = Progress(identity(TOPICS, "model-a"))
    for day, limit in (("Friday", LIMIT), ("Monday", 24)):
        before = service.calls
        budget = Budget(limit)
        result = run(TOPICS, "model-a", service, [budget], progress)
        print(f"{day}, budget: {limit} units")
        print(f"  {service.calls - before} calls, {budget.spent} units, {result}")


if __name__ == "__main__":
    main()
