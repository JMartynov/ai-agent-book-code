"""Chapter 22: three gates see the same results, and only one of them sees the gaps."""

from __future__ import annotations

from ch22.ages import Last, line
from ch22.gate import first, second, third
from ch22.guard import SHORTER
from ch22.program import NEW_LINE, is_ours, is_ours_repaired, play
from ch22.results import Result
from ch22.rules import RULES, Rules, judge, weaker
from ch22.suite import COMPLETE, PIPELINE, run
from ch22.version import same
from ch22.workflow import Step, Workflow, problems

PINNED = "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1"
KEY = frozenset({"HELPDESK_KEY"})
PARTS = ("code", "prompt")

# The mistake of Friday


def test_a_new_first_line_gives_three_notes() -> None:
    ticket = play(NEW_LINE, is_ours)

    assert len(ticket) == 4  # the question, and three notes


def test_the_old_first_line_gives_one_note() -> None:
    ticket = play("Draft, check it", is_ours)

    assert len(ticket) == 2


def test_a_connector_that_knows_the_new_line_gives_one_note() -> None:
    ticket = play(NEW_LINE, is_ours_repaired)

    assert len(ticket) == 2


def test_the_repaired_connector_still_knows_the_old_notes() -> None:
    ticket = play("Draft, check it", is_ours_repaired)

    assert len(ticket) == 2


def test_the_pipeline_without_the_connector_skips_three_tests() -> None:
    results = run(PIPELINE)

    assert results[3:] == [
        Result("one note", "skipped", "no connector here"),
        Result("note of a colleague", "skipped", "no connector here"),
        Result("file names", "skipped", "no Windows here"),
    ]


def test_a_complete_computer_finds_the_mistake() -> None:
    assert Result("one note", "failed", "3 notes, not 1") in run(COMPLETE)


def test_the_connector_does_not_take_the_note_of_a_colleague_for_ours() -> None:
    assert Result("note of a colleague", "passed") in run(COMPLETE)


# The first gate: only failures count


def test_the_first_gate_is_green_although_the_important_test_was_skipped() -> None:
    assert first(run(PIPELINE)) == "green"


def test_a_failed_test_stops_the_first_gate() -> None:
    assert first([Result("one note", "failed")]) == "stop: one note"


def test_the_first_gate_is_green_when_nothing_has_run() -> None:
    assert first([]) == "green"


# The second gate: a skip needs a reason


def test_a_skip_without_an_allowed_reason_is_named() -> None:
    results = [Result("a", "passed"), Result("b", "skipped", "no connector here")]

    assert second(results, {}) == "not checked: b (no connector here)"


def test_an_allowed_skip_is_green() -> None:
    results = [Result("a", "passed"), Result("b", "skipped", "no Windows here")]

    assert second(results, {"b": "no Windows here"}) == "green"


def test_an_allowed_skip_with_another_reason_is_named() -> None:
    results = [Result("a", "passed"), Result("b", "skipped", "no connector here")]

    verdict = second(results, {"b": "no Windows here"})

    assert verdict == "not checked: b (no connector here)"


def test_a_failure_counts_more_than_a_skip() -> None:
    results = [Result("a", "failed", "wrong"), Result("b", "skipped", "no key")]

    assert second(results, {}) == "stop: a (wrong)"


def test_an_unknown_state_stops_the_second_gate() -> None:
    assert second([Result("a", "error", "crash")], {}) == "stop: a (crash)"


def test_a_run_without_results_is_not_green() -> None:
    assert second([], {}) == "not checked: no test has passed"


def test_a_run_with_only_allowed_skips_is_not_green() -> None:
    results = [Result("a", "skipped", "no Windows here")]

    verdict = second(results, {"a": "no Windows here"})

    assert verdict == "not checked: no test has passed"


def test_a_run_without_a_passed_test_still_names_the_skips() -> None:
    verdict = second([Result("a", "skipped", "no key")], {})

    assert verdict == "not checked: a (no key), no test has passed"


def test_the_second_gate_does_not_see_a_test_that_is_gone() -> None:
    results = [Result("first line", "passed")]

    assert second(results, RULES.may_skip) == "green"


# The third gate: a list says which tests there should be


def test_a_test_that_is_gone_is_named() -> None:
    rules = Rules(expected=("a", "b"), may_skip={})

    assert third([Result("a", "passed")], rules) == "not checked: b (no result)"


def test_a_test_that_is_not_on_the_list_is_named() -> None:
    rules = Rules(expected=("a",), may_skip={})
    results = [Result("a", "passed"), Result("new", "passed")]

    assert third(results, rules) == "not checked: new (not on the list)"


def test_the_third_gate_still_asks_for_reasons() -> None:
    rules = Rules(expected=("a", "b"), may_skip={})
    results = [Result("a", "passed"), Result("b", "skipped", "no key")]

    assert third(results, rules) == "not checked: b (no key)"


def test_the_third_gate_is_green_when_everything_is_explained() -> None:
    rules = Rules(expected=("a", "b"), may_skip={"b": "no Windows here"})
    results = [Result("a", "passed"), Result("b", "skipped", "no Windows here")]

    assert third(results, rules) == "green"


# The age of a result


def test_a_fresh_result_shows_its_age() -> None:
    last = Last("real helpdesk", "green", days=2, changes=9)

    assert line(last, most_days=3) == "real helpdesk: green 2 days and 9 changes ago"


def test_a_result_at_the_limit_still_counts() -> None:
    last = Last("real helpdesk", "green", days=3, changes=9)

    assert line(last, most_days=3) == "real helpdesk: green 3 days and 9 changes ago"


def test_a_result_one_day_above_the_limit_does_not_count() -> None:
    last = Last("real helpdesk", "red", days=4, changes=9)

    assert line(last, most_days=3) == (
        "real helpdesk: not checked, last red 4 days and 9 changes ago"
    )


def test_an_old_result_counts_as_not_checked() -> None:
    last = Last("real model", "green", days=23, changes=71)

    assert line(last, most_days=14).startswith("real model: not checked")


# A change must not judge itself


def test_a_change_that_shortens_the_list_is_named() -> None:
    before = Rules(expected=("a", "b"), may_skip={})
    after = Rules(expected=("a",), may_skip={})

    assert weaker(before, after) == ["no longer expected: b"]


def test_a_change_that_allows_one_more_skip_is_named() -> None:
    before = Rules(expected=("a",), may_skip={})
    after = Rules(expected=("a",), may_skip={"a": "no key"})

    assert weaker(before, after) == ["may now be skipped: a"]


def test_a_change_that_allows_another_reason_is_named() -> None:
    before = Rules(expected=("a",), may_skip={"a": "no Windows here"})
    after = Rules(expected=("a",), may_skip={"a": "no connector here"})

    assert weaker(before, after) == ["may now be skipped: a"]


def test_the_example_of_a_shorter_list_is_shorter() -> None:
    assert weaker(RULES, SHORTER) == ["no longer expected: one note"]


def test_a_change_cannot_remove_a_test_from_the_rules_that_judge_it() -> None:
    before = Rules(expected=("a", "b"), may_skip={})
    after = Rules(expected=("a",), may_skip={})

    assert third([Result("a", "passed")], judge(before, after)) == (
        "not checked: b (no result)"
    )


def test_a_change_cannot_allow_its_own_skip() -> None:
    before = Rules(expected=("a",), may_skip={})
    after = Rules(expected=("a",), may_skip={"a": "no key"})

    assert judge(before, after).may_skip == {}


def test_a_change_that_brings_the_line_for_its_new_test_is_green() -> None:
    before = Rules(expected=("a",), may_skip={})
    after = Rules(expected=("a", "new"), may_skip={})
    results = [Result("a", "passed"), Result("new", "passed")]

    assert third(results, judge(before, after)) == "green"


def test_a_longer_list_makes_no_gate_weaker() -> None:
    before = Rules(expected=("a",), may_skip={})
    after = Rules(expected=("a", "b"), may_skip={})

    assert weaker(before, after) == []


# Side notes: the pipeline as data, and the version that runs


def test_a_careful_workflow_has_no_problem() -> None:
    workflow = Workflow(
        (Step("get the code", PINNED), Step("test", run="pytest", keys=KEY))
    )

    assert problems(workflow) == []


def test_an_action_named_by_a_tag_is_reported() -> None:
    workflow = Workflow((Step("get the code", "actions/checkout@v7"),))

    assert problems(workflow) == ["get the code: the action is not pinned to a commit"]


def test_a_short_commit_id_is_reported() -> None:
    workflow = Workflow((Step("get the code", "actions/checkout@3d3c42e"),))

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
