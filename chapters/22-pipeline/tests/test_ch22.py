"""What the example of chapter 22 promises."""

from __future__ import annotations

from ch22.gate import first, second
from ch22.results import TEN, Result
from ch22.version import same
from ch22.workflow import Step, Workflow, problems, weaker

EXPECTED = ["rules", "whole ticket"]
PINNED = "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1"
KEY = frozenset({"HELPDESK_KEY"})
PARTS = ("code", "prompt")


def test_the_first_gate_is_green_with_skipped_tests() -> None:
    assert first(TEN) == "green"


def test_a_failed_test_stops_the_first_gate() -> None:
    assert first([Result("rules", "failed")]) == "stop: rules"


def test_a_failed_test_stops_the_second_gate() -> None:
    assert second([Result("rules", "failed")], EXPECTED, {}) == "stop: rules"


def test_an_unknown_state_stops_the_second_gate() -> None:
    assert second([Result("rules", "error")], [], {"rules": ""}) == "stop: rules"


def test_an_expected_test_that_was_skipped_is_named() -> None:
    results = [
        Result("rules", "passed"),
        Result("whole ticket", "skipped", "no package"),
    ]

    assert second(results, EXPECTED, {}) == "not checked: whole ticket"


def test_an_allowed_skip_does_not_stop_the_change() -> None:
    results = [
        Result("rules", "passed"),
        Result("linux only", "skipped", "needs Linux"),
    ]

    verdict = second(results, ["rules", "linux only"], {"linux only": "needs Linux"})

    assert verdict == "green"


def test_an_allowed_skip_with_another_reason_is_named() -> None:
    results = [Result("rules", "passed"), Result("linux only", "skipped", "no package")]

    verdict = second(results, ["rules", "linux only"], {"linux only": "needs Linux"})

    assert verdict == "not checked: linux only"


def test_an_expected_test_that_disappeared_is_named() -> None:
    assert (
        second([Result("rules", "passed")], EXPECTED, {}) == "not checked: whole ticket"
    )


def test_a_run_without_any_test_is_not_green() -> None:
    assert second([], ["rules"], {}) == "not checked: rules"


def test_an_empty_list_of_expected_tests_is_not_green() -> None:
    assert second([], [], {}).startswith("not checked")


def test_a_careful_workflow_has_no_problem() -> None:
    workflow = Workflow(
        (Step("get the code", PINNED), Step("test", run="pytest", keys=KEY))
    )

    assert problems(workflow) == []


def test_an_action_named_by_a_tag_is_reported() -> None:
    workflow = Workflow((Step("get the code", "actions/checkout@v7"),))

    assert problems(workflow) == ["get the code: the action is not pinned to a commit"]


def test_text_of_a_stranger_in_a_command_is_reported() -> None:
    greet = Step("greet", run="echo ${{ github.event.issue.title }}")

    assert problems(Workflow((greet,))) == [
        "greet: text of a stranger inside a command"
    ]


def test_the_branch_name_of_a_stranger_is_reported() -> None:
    greet = Step("greet", run="echo ${{github.head_ref}}")

    assert problems(Workflow((greet,))) == [
        "greet: text of a stranger inside a command"
    ]


def test_a_right_to_write_is_reported() -> None:
    assert problems(Workflow((), rights="write")) == ["the whole pipeline may write"]


def test_a_key_in_two_steps_is_reported() -> None:
    workflow = Workflow((Step("one", keys=KEY), Step("two", keys=KEY)))

    assert problems(workflow) == ["more than one step has keys"]


def test_a_change_that_removes_its_own_check_is_reported() -> None:
    before = Workflow((), required=frozenset({"rules", "retry"}))
    after = Workflow((), required=frozenset({"rules"}))

    assert weaker(before, after) == ["retry"]


def test_the_same_parts_are_the_same_version() -> None:
    assert (
        same(PARTS, {"code": "a1", "prompt": "p1"}, {"code": "a1", "prompt": "p1"})
        == "yes"
    )


def test_a_changed_prompt_is_another_version() -> None:
    assert (
        same(PARTS, {"code": "a1", "prompt": "p1"}, {"code": "a1", "prompt": "p2"})
        == "no"
    )


def test_a_part_that_nobody_records_makes_the_answer_unknown() -> None:
    assert same(PARTS, {"code": "a1", "prompt": "p1"}, {"code": "a1"}) == "unknown"


def test_a_known_difference_counts_more_than_an_unknown_part() -> None:
    assert same(PARTS, {"code": "a1", "prompt": "p1"}, {"code": "a2"}) == "no"


def test_a_part_that_is_missing_on_both_sides_is_unknown() -> None:
    assert same(PARTS, {"code": "a1"}, {"code": "a1"}) == "unknown"


def test_an_empty_list_of_parts_is_unknown() -> None:
    assert same((), {"code": "a1"}, {"code": "a1"}) == "unknown"


def test_an_empty_value_is_not_recorded() -> None:
    assert same(("prompt",), {"prompt": ""}, {"prompt": ""}) == "unknown"
