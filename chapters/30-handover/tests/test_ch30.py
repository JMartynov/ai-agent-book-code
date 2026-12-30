"""Chapter 30: an important sentence comes with a way to notice that it is false."""

from __future__ import annotations

from datetime import date

from ch30.claims import (
    CLAIMS,
    STEPS,
    Claim,
    core_imports_no_connector,
    runbook_names_exist,
    runbook_stops_the_agent,
    state,
    stops_the_build,
)
from ch30.file_check import missing
from ch30.project import (
    NEW_RUNBOOK,
    agent_writes,
    follow_the_runbook,
    on_your_last_day,
    rename_the_switch,
)

DAY = date(2027, 12, 9)
SOON = date(2028, 1, 9)


def test_the_file_check_accepts_a_page_with_an_old_name() -> None:
    project = on_your_last_day()
    rename_the_switch(project)

    assert missing(project) == []


def test_the_file_check_finds_a_missing_page() -> None:
    project = on_your_last_day()
    del project["RUNBOOK.md"]

    assert missing(project) == ["RUNBOOK.md"]


def test_a_file_that_a_text_names_is_missed() -> None:
    project = on_your_last_day()
    project["README.md"] += " Read also SETUP.md."

    assert missing(project) == ["SETUP.md"]


def test_on_your_last_day_the_page_stops_the_agent() -> None:
    project = on_your_last_day()

    follow_the_runbook(project)

    assert not agent_writes(project)


def test_after_the_rename_the_same_page_does_not_stop_the_agent() -> None:
    project = on_your_last_day()
    rename_the_switch(project)

    follow_the_runbook(project)

    assert agent_writes(project)


def test_the_new_page_stops_the_agent() -> None:
    project = on_your_last_day()
    rename_the_switch(project)
    project["RUNBOOK.md"] = NEW_RUNBOOK

    follow_the_runbook(project)

    assert not agent_writes(project)


def test_on_your_last_day_the_steps_are_true() -> None:
    assert state(STEPS, on_your_last_day(), DAY) == "true"


def test_a_renamed_switch_makes_the_steps_false() -> None:
    project = on_your_last_day()
    rename_the_switch(project)

    assert state(STEPS, project, DAY) == "false"


def test_a_corrected_page_is_true_again() -> None:
    project = on_your_last_day()
    rename_the_switch(project)
    project["RUNBOOK.md"] = NEW_RUNBOOK

    assert state(STEPS, project, DAY) == "true"


def test_a_page_without_steps_is_not_true() -> None:
    project = on_your_last_day()
    project["RUNBOOK.md"] = "These steps switch it off: look into the file."

    assert state(STEPS, project, DAY) == "false"


def test_an_agent_that_is_already_off_proves_nothing() -> None:
    project = on_your_last_day()
    project["switches.json"] = '{"model": false}'

    assert not runbook_stops_the_agent(project)


def test_the_check_does_not_touch_the_real_switch() -> None:
    project = on_your_last_day()

    runbook_stops_the_agent(project)

    assert agent_writes(project)


def test_the_weaker_check_finds_an_old_name() -> None:
    project = on_your_last_day()
    rename_the_switch(project)

    assert not runbook_names_exist(project)


def test_the_weaker_check_is_not_green_when_it_finds_no_name() -> None:
    project = on_your_last_day()
    project["RUNBOOK.md"] = "Switch the agent off."

    assert not runbook_names_exist(project)


def test_the_weaker_check_accepts_the_wrong_switch() -> None:
    project = on_your_last_day()
    project["RUNBOOK.md"] = "Set `writing` to `false` in `switches.json`."

    assert runbook_names_exist(project)
    assert not runbook_stops_the_agent(project)


def test_the_weaker_check_is_not_fooled_by_a_name_that_somebody_added() -> None:
    project = on_your_last_day()
    rename_the_switch(project)
    follow_the_runbook(project)

    assert '"model"' in project["switches.json"]
    assert not runbook_names_exist(project)


def test_a_connector_in_the_core_is_found() -> None:
    project = on_your_last_day()
    project["core.py"] += "\nfrom alpha_connector import Desk"

    assert not core_imports_no_connector(project)


def test_a_sentence_without_a_check_is_only_believed() -> None:
    claim = Claim("Promises in other words can pass.", "LIMITS.md", "Mara", SOON)

    assert state(claim, on_your_last_day(), DAY) == "believed"


def test_a_believed_sentence_comes_back_on_its_date() -> None:
    claim = Claim("Promises in other words can pass.", "LIMITS.md", "Mara", DAY)

    assert state(claim, on_your_last_day(), DAY) == "look again"


def test_a_sentence_without_an_owner_is_reported() -> None:
    claim = Claim("Somebody looks at the six signs.", "SIGNS.md", "", SOON)

    assert state(claim, on_your_last_day(), DAY) == "no owner"


def test_a_sentence_that_was_deleted_is_reported() -> None:
    claim = Claim("Somebody looks at the seven signs.", "SIGNS.md", "Kim", SOON)

    assert state(claim, on_your_last_day(), DAY) == "not in the file"


def test_a_sentence_in_a_file_that_was_deleted_is_reported() -> None:
    claim = Claim("Somebody looks at the six signs.", "SIGNS.md", "Kim", SOON)

    assert state(claim, {}, DAY) == "not in the file"


def test_a_false_sentence_stops_the_build() -> None:
    assert stops_the_build("false")


def test_a_sentence_without_an_owner_stops_the_build() -> None:
    assert stops_the_build("no owner")


def test_a_sentence_that_was_deleted_stops_the_build() -> None:
    assert stops_the_build("not in the file")


def test_a_date_does_not_stop_the_build() -> None:
    assert not stops_the_build("look again")


def test_nobody_has_registered_the_sentence_about_two_teams() -> None:
    project = on_your_last_day()

    assert "serves two teams" in project["README.md"]
    assert "two teams" not in str(CLAIMS)
