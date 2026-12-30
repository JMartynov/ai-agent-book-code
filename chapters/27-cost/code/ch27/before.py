"""The program says that it has stopped: ``python -m ch27.before``."""

from __future__ import annotations

from . import naive_run
from .service import FakeService

TOPICS = {"sign-in": 3, "import": 8, "export": 2}
LIMIT = 10


class PrintingService(FakeService):
    """Says when a call arrives."""

    def call(self) -> int | None:
        cost = super().call()
        print(f"  call {self.calls}")
        return cost


def main() -> None:
    print(f"Budget: {LIMIT} units. Each call costs 2.")
    service = PrintingService()
    naive_run.run(TOPICS, service, LIMIT)
    print(f"Spent: {2 * service.calls} units")


if __name__ == "__main__":
    main()
