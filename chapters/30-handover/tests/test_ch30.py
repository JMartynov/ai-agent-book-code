"""What the example of chapter 30 promises."""

from __future__ import annotations

from datetime import date

from ch30.claims import (
    Claim,
    core_knows_no_connector,
    nothing_is_built,
    runbook_names_exist,
    state,
)
from ch30.demo import CLAIMS
from ch30.file_check import missing
from ch30.project import agent_answers, follow_the_runbook, new_project

DAY = date(2027, 4, 1)
SOON = date(2027, 5, 1)


def test_the_file_check_accepts_a_project_with_two_false_sentences() -> None:
    assert missing(new_project()) == []


def test_the_file_check_finds_a_missing_runbook() -> None:
    project = new_project()
    del project["RUNBOOK.md"]

    assert missing(project) == ["RUNBOOK.md"]


def test_a_required_file_is_missed_when_no_text_names_it() -> None:
    assert missing({}) == ["DECISIONS.md", "README.md", "RUNBOOK.md"]


def test_a_file_that_a_text_names_is_missed() -> None:
    project = new_project()
    project["README.md"] += " Read also SETUP.md."

    assert missing(project) == ["SETUP.md"]


def test_the_old_runbook_does_not_stop_the_agent() -> None:
    project = new_project()

    follow_the_runbook(project)

    assert agent_answers(project)


def test_a_corrected_runbook_stops_the_agent() -> None:
    project = new_project()
    project["RUNBOOK.md"] = "Set `ai_enabled` to `no` in `settings.txt`."

    follow_the_runbook(project)

    assert not agent_answers(project)


def test_a_renamed_switch_makes_the_runbook_false() -> None:
    claim = Claim("Set `agent_enabled`", "RUNBOOK.md", "Ben", SOON, runbook_names_exist)

    assert state(claim, new_project(), DAY) == "false"


def test_a_corrected_runbook_is_true() -> None:
    project = new_project()
    project["RUNBOOK.md"] = "Set `ai_enabled` to `no` in `settings.txt`."
    claim = Claim("Set `ai_enabled`", "RUNBOOK.md", "Ben", SOON, runbook_names_exist)

    assert state(claim, project, DAY) == "true"


def test_a_runbook_without_a_marked_name_is_not_true() -> None:
    project = new_project()
    project["RUNBOOK.md"] = "Set agent_enabled to no."

    assert not runbook_names_exist(project)


def test_the_first_test_file_makes_the_readme_false() -> None:
    claim = Claim("has not started", "README.md", "Ana", SOON, nothing_is_built)

    assert state(claim, new_project(), DAY) == "false"


def test_a_sentence_without_a_check_is_only_believed() -> None:
    claim = Claim("within one hour", "DECISIONS.md", "Ana", SOON)

    assert state(claim, new_project(), DAY) == "believed"


def test_a_believed_sentence_comes_back_on_its_date() -> None:
    claim = Claim("within one hour", "DECISIONS.md", "Ana", DAY)

    assert state(claim, new_project(), DAY) == "look again"


def test_a_sentence_without_an_owner_is_reported() -> None:
    claim = Claim("within one hour", "DECISIONS.md", "", SOON)

    assert state(claim, new_project(), DAY) == "no owner"


def test_a_sentence_that_was_deleted_is_reported() -> None:
    claim = Claim("within two hours", "DECISIONS.md", "Ana", SOON)

    assert state(claim, new_project(), DAY) == "not in the file"


def test_a_sentence_in_a_file_that_was_deleted_is_reported() -> None:
    claim = Claim("within one hour", "DECISIONS.md", "Ana", SOON)

    assert state(claim, {}, DAY) == "not in the file"


def test_a_connector_in_the_core_is_found() -> None:
    project = new_project()
    project["core.py"] = "import first_connector"

    assert not core_knows_no_connector(project)


def test_nobody_has_registered_the_sentence_about_tom() -> None:
    assert "refunds go to Tom" in new_project()["README.md"]
    assert "Tom" not in str(CLAIMS)
