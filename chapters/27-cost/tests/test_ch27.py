"""What the example of chapter 27 promises."""

from __future__ import annotations

import pytest
from ch27 import careful_run, naive_run
from ch27.budget import Budget, reserve, settle
from ch27.careful_run import Progress, identity
from ch27.service import FakeService


class BrokenService(FakeService):
    def __init__(self, error: Exception) -> None:
        super().__init__()
        self.error = error

    def call(self) -> int | None:
        raise self.error


def test_the_first_version_calls_the_service_after_its_stop(
    capsys: pytest.CaptureFixture[str],
) -> None:
    service = FakeService()

    naive_run.run({"letters": 3, "import": 8}, service, limit=10)

    assert capsys.readouterr().out == "  stopped at the budget\n"
    assert service.calls == 11


def test_the_first_version_starts_no_further_task_after_its_stop() -> None:
    service = FakeService()

    naive_run.run({"import": 8, "report": 2}, service, limit=10)

    assert service.calls == 8


def test_the_first_version_does_not_see_a_missing_cost() -> None:
    watcher = naive_run.Watcher(limit=10)

    watcher.saw(None)

    assert watcher.spent == 0


def test_the_next_call_is_refused_when_it_could_pass_the_limit() -> None:
    service = FakeService()
    budget = Budget(10)
    progress = Progress(identity({"import": 8}, "model-a"))

    result = careful_run.run({"import": 8}, "model-a", service, [budget], progress)

    assert result == "paused in import"
    assert service.calls == 4
    assert budget.spent == 8


def test_an_unknown_cost_is_charged_as_the_worst_case() -> None:
    service = FakeService(silent={1, 2, 3})
    budget = Budget(10)
    progress = Progress(identity({"import": 8}, "model-a"))

    careful_run.run({"import": 8}, "model-a", service, [budget], progress)

    assert service.calls == 3
    assert budget.spent == 9


def test_a_paused_run_continues_without_repeating_finished_tasks() -> None:
    tasks = {"letters": 3, "report": 2}
    service = FakeService()
    progress = Progress(identity(tasks, "model-a"))
    first = careful_run.run(tasks, "model-a", service, [Budget(8)], progress)

    second = careful_run.run(tasks, "model-a", service, [Budget(10)], progress)

    assert (first, second) == ("paused in report", "finished")
    assert service.calls == 5


def test_a_run_with_another_model_is_not_the_paused_run() -> None:
    progress = Progress(identity({"letters": 3}, "model-a"))

    with pytest.raises(ValueError, match="not the paused run"):
        careful_run.run({"letters": 3}, "model-b", FakeService(), [Budget(9)], progress)


def test_a_run_with_other_tasks_is_not_the_paused_run() -> None:
    progress = Progress(identity({"letters": 3}, "model-a"))

    with pytest.raises(ValueError, match="not the paused run"):
        careful_run.run({"letters": 4}, "model-a", FakeService(), [Budget(9)], progress)


@pytest.mark.parametrize("error", [ConnectionError(), TimeoutError()])
def test_a_call_without_an_answer_is_charged_as_the_worst_case(
    error: Exception,
) -> None:
    budget = Budget(3)
    progress = Progress(identity({"letters": 1}, "model-a"))

    careful_run.run({"letters": 1}, "model-a", BrokenService(error), [budget], progress)

    assert budget == Budget(3, spent=3, reserved=0)


def test_two_reservations_cannot_use_the_same_units() -> None:
    budget = Budget(5)

    assert reserve([budget], 3)
    assert not reserve([budget], 3)


def test_the_unused_part_of_a_reservation_comes_back() -> None:
    budget = Budget(5)
    reserve([budget], 3)

    settle([budget], 3, 2)

    assert budget == Budget(5, spent=2, reserved=0)


def test_one_customer_cannot_use_the_budget_of_another() -> None:
    everybody, first, second = Budget(100), Budget(3), Budget(3)
    reserve([everybody, first], 3)

    assert not reserve([everybody, first], 3)
    assert reserve([everybody, second], 3)


def test_a_refused_reservation_takes_nothing() -> None:
    everybody, customer = Budget(100), Budget(2)

    assert not reserve([everybody, customer], 3)
    assert everybody == Budget(100)
