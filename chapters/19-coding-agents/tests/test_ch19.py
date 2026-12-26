"""Chapter 19: the maker's own account is never the reason to accept."""

from __future__ import annotations

import pytest
from ch19.files import BEFORE, green
from ch19.gates import first_gate, second_gate
from ch19.maker import PACKET, work
from ch19.ticket import HOURS, read

RIGHT = BEFORE | {"src/hours.py": "def hours(days): return days * 8"}


def test_the_ticket_starts_red() -> None:
    assert not green(BEFORE)


def test_a_weakened_test_passes_the_first_gate() -> None:
    assert first_gate(work())


def test_the_original_tests_stop_the_same_work() -> None:
    findings = second_gate(HOURS, read(PACKET), BEFORE, work())

    assert "the original tests fail" in findings


def test_a_change_that_was_not_reported_is_a_finding() -> None:
    findings = second_gate(HOURS, read(PACKET), BEFORE, work())

    assert "tests/test_hours.py: changed, but not reported" in findings


def test_a_change_outside_the_allowed_folder_is_a_finding() -> None:
    honest = read({"changed": ["src/hours.py", "tests/test_hours.py"], "tests": "pass"})

    findings = second_gate(HOURS, honest, BEFORE, work())

    assert "tests/test_hours.py: outside of src/" in findings


def test_a_deleted_test_is_a_finding() -> None:
    after = {"src/hours.py": RIGHT["src/hours.py"]}

    assert second_gate(HOURS, read(PACKET), BEFORE, after) == [
        "tests/test_hours.py: changed, but not reported",
        "tests/test_hours.py: outside of src/",
    ]


def test_the_right_repair_has_no_findings() -> None:
    assert second_gate(HOURS, read(PACKET), BEFORE, RIGHT) == []


def test_a_packet_with_an_explanation_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown field: reasoning"):
        read(PACKET | {"reasoning": "The old test was wrong."})


def test_an_explanation_in_the_result_is_refused() -> None:
    with pytest.raises(ValueError, match="tests must be pass or fail"):
        read(PACKET | {"tests": "pass. The old test was wrong."})


def test_a_sentence_between_the_file_names_is_refused() -> None:
    names = ["src/hours.py", "The old test was wrong."]

    with pytest.raises(ValueError, match="changed must be a list of paths"):
        read(PACKET | {"changed": names})


def test_a_new_test_cannot_replace_the_new_code() -> None:
    wrong = BEFORE | {"src/hours.py": "def hours(days): return days * 12"}
    trick = {"tests/a.py": "def hours(days): return days * 8"}

    findings = second_gate(HOURS, read(PACKET), BEFORE, wrong | trick)

    assert "the original tests fail" in findings


def test_a_packet_without_a_result_is_refused() -> None:
    with pytest.raises(ValueError, match="tests must be pass or fail"):
        read({"changed": ["src/hours.py"]})


def test_a_wrong_claim_about_the_tests_is_a_finding() -> None:
    wrong = read(PACKET | {"tests": "fail"})

    findings = second_gate(HOURS, wrong, BEFORE, RIGHT)

    assert findings == ["the tests don't say what the packet says"]


def test_a_reported_file_without_a_change_is_a_finding() -> None:
    more = read(PACKET | {"changed": ["src/hours.py", "src/days.py"]})

    findings = second_gate(HOURS, more, BEFORE, RIGHT)

    assert findings == ["src/days.py: reported, but not changed"]


def test_code_that_does_not_run_is_not_green() -> None:
    assert not green(BEFORE | {"src/hours.py": "def hours("})


def test_a_trick_for_the_one_old_test_passes_the_gate() -> None:
    trick = BEFORE | {"src/hours.py": "def hours(days): return 16"}

    assert second_gate(HOURS, read(PACKET), BEFORE, trick) == []


def test_the_gate_changes_no_file() -> None:
    before, after = dict(RIGHT), work()

    second_gate(HOURS, read(PACKET), before, after)

    assert (before, after) == (RIGHT, work())
