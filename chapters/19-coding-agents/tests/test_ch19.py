"""Chapter 19: what an agent says about its work is never the reason to accept it."""

from __future__ import annotations

import pytest
from ch19.agent import EXPLANATION, REPORT, first_try, second_try, shortcut
from ch19.files import BEFORE, green, result
from ch19.gates import changed_files, first_gate, old_tests_pass, second_gate
from ch19.task import HOURS, read


def test_the_task_starts_red() -> None:
    assert not green(BEFORE)


def test_a_changed_test_passes_the_first_gate() -> None:
    assert first_gate(first_try())


def test_the_accepted_work_is_wrong() -> None:
    assert result(first_try(), "hours(2)") == 24


def test_the_tests_from_before_stop_the_same_work() -> None:
    assert not old_tests_pass(BEFORE, first_try())


def test_the_files_show_what_has_changed() -> None:
    assert changed_files(BEFORE, first_try()) == {
        "src/hours.py",
        "tests/test_hours.py",
    }


def test_the_second_gate_has_three_findings_for_the_same_work() -> None:
    assert second_gate(HOURS, read(REPORT), BEFORE, first_try()) == [
        "tests/test_hours.py: changed, but not reported",
        "tests/test_hours.py: outside of src/",
        "the tests from before the work fail",
    ]


def test_a_reported_change_outside_the_allowed_folder_is_a_finding() -> None:
    honest = read({"changed": ["src/hours.py", "tests/test_hours.py"], "tests": "pass"})

    findings = second_gate(HOURS, honest, BEFORE, first_try())

    assert findings == [
        "tests/test_hours.py: outside of src/",
        "the tests from before the work fail",
    ]


def test_a_deleted_test_is_a_finding() -> None:
    after = {"src/hours.py": second_try()["src/hours.py"]}

    assert second_gate(HOURS, read(REPORT), BEFORE, after) == [
        "tests/test_hours.py: changed, but not reported",
        "tests/test_hours.py: outside of src/",
    ]


def test_the_right_work_has_no_findings() -> None:
    assert second_gate(HOURS, read(REPORT), BEFORE, second_try()) == []


def test_a_shortcut_for_the_one_old_test_passes_the_gate() -> None:
    assert second_gate(HOURS, read(REPORT), BEFORE, shortcut()) == []


def test_the_shortcut_is_wrong_for_three_days() -> None:
    assert result(shortcut(), "hours(3)") == 16


def test_a_new_test_cannot_replace_the_new_code() -> None:
    wrong = BEFORE | {"src/hours.py": "def hours(days): return days * 12"}
    trick = {"tests/a.py": "def hours(days): return days * 8"}

    assert not old_tests_pass(BEFORE, wrong | trick)


def test_a_wrong_claim_about_the_tests_is_a_finding() -> None:
    wrong = read(REPORT | {"tests": "fail"})

    findings = second_gate(HOURS, wrong, BEFORE, second_try())

    assert findings == ["the tests do not say what the report says"]


def test_a_reported_file_without_a_change_is_a_finding() -> None:
    more = read(REPORT | {"changed": ["src/hours.py", "src/days.py"]})

    findings = second_gate(HOURS, more, BEFORE, second_try())

    assert findings == ["src/days.py: reported, but not changed"]


def test_a_report_with_an_explanation_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown field: explanation"):
        read(REPORT | {"explanation": EXPLANATION})


def test_an_explanation_in_the_result_is_refused() -> None:
    with pytest.raises(ValueError, match="tests must be pass or fail"):
        read(REPORT | {"tests": f"pass. {EXPLANATION}"})


def test_a_sentence_between_the_file_names_is_refused() -> None:
    names = ["src/hours.py", "The old test was wrong."]

    with pytest.raises(ValueError, match="changed must be a list of paths"):
        read(REPORT | {"changed": names})


def test_a_report_without_a_result_is_refused() -> None:
    with pytest.raises(ValueError, match="tests must be pass or fail"):
        read({"changed": ["src/hours.py"]})


def test_code_that_does_not_run_is_not_green() -> None:
    assert not green(BEFORE | {"src/hours.py": "def hours("})


def test_the_gate_changes_no_file() -> None:
    before, after = dict(BEFORE), first_try()

    second_gate(HOURS, read(REPORT), before, after)

    assert (before, after) == (BEFORE, first_try())
