"""Chapter 2: what the text says about the two projects is true for the code."""

from __future__ import annotations

from dataclasses import replace

import pytest
from ch02 import boundary, silent_log, speaking_log
from ch02.demo import CHANGE
from ch02.records import Record, read_record, read_records

CORE_RULE = Record(
    id="D-001",
    title="The core knows no helpdesk.",
    status="accepted",
    owner="the core team lead",
    why="Helpdesks change without asking us.",
    rejected="Helpdesk code inside the core.",
    price="One more interface to maintain.",
    reopen_when="Two years have passed with only one helpdesk.",
    check="boundary.py",
)


# The first project


def test_the_first_check_reports_nothing_about_our_records() -> None:
    assert silent_log.problems(read_records()) == []


@pytest.mark.parametrize(
    "field",
    ["title", "status", "owner", "why", "rejected", "price", "reopen_when"],
)
def test_the_first_check_notices_an_empty_field(field: str) -> None:
    incomplete = replace(CORE_RULE, **{field: ""})

    assert silent_log.problems([incomplete]) == ["D-001: a field is empty"]


def test_a_field_on_two_lines_is_explained() -> None:
    with pytest.raises(ValueError, match="write each field on one line"):
        read_record("D-009", "why: The first line\nand the second line\n")


def test_a_status_with_a_capital_letter_is_refused() -> None:
    with pytest.raises(ValueError, match="status must be one of"):
        read_record("D-009", "title: Use a queue.\nstatus: Proposed\n")


def test_in_effect_with_a_capital_letter_is_refused() -> None:
    with pytest.raises(ValueError, match="write 'in effect: yes'"):
        read_record("D-009", "title: x\nstatus: proposed\nin effect: Yes\n")


def test_an_unknown_field_is_reported_with_its_record() -> None:
    with pytest.raises(ValueError, match=r"D-009.*colour"):
        read_record("D-009", "title: x\nstatus: proposed\ncolour: red\n")


# A check that quotes the decision


def test_the_refusal_names_the_decision_with_its_reason_plus_owner() -> None:
    refusals = boundary.refusals(CHANGE, CORE_RULE)

    assert refusals == [
        "Line 1 imports connector_alpha.\n"
        "D-001: The core knows no helpdesk.\n"
        "Why: Helpdesks change without asking us.\n"
        "To change this decision, talk to the core team lead."
    ]


def test_an_ordinary_import_passes() -> None:
    assert boundary.refusals("import json\n", CORE_RULE) == []


@pytest.mark.parametrize(
    "change",
    [
        "import json, connector_beta\n",
        "from plugins import connector_beta\n",
        "import plugins.connector_beta\n",
        "def f() -> None:\n    import connector_beta\n",
    ],
)
def test_each_form_of_import_is_found(change: str) -> None:
    assert len(boundary.refusals(change, CORE_RULE)) == 1


def test_a_connector_loaded_by_a_string_is_not_found() -> None:
    change = "__import__('connector_alpha')\n"

    assert boundary.refusals(change, CORE_RULE) == []


def test_a_connector_with_another_name_is_not_found() -> None:
    assert boundary.refusals("import helpdesk_alpha\n", CORE_RULE) == []


def test_an_import_that_never_runs_is_refused_too() -> None:
    change = (
        "from typing import TYPE_CHECKING\n"
        "if TYPE_CHECKING:\n"
        "    from connector_alpha import Ticket\n"
    )

    assert len(boundary.refusals(change, CORE_RULE)) == 1


def test_the_price_of_the_check_is_a_refused_name_that_only_looks_like_one() -> None:
    change = "from core.config import connector_timeout\n"

    assert len(boundary.refusals(change, CORE_RULE)) == 1


# The status


def test_our_records_have_two_open_points() -> None:
    assert speaking_log.status_problems(read_records()) == [
        "D-002 is in effect, but the product owner has not agreed",
        "D-004 still waits for its check",
    ]


def test_an_open_proposal_is_not_a_problem() -> None:
    proposal = Record(id="D-007", title="Use a queue.", status="proposed")

    assert speaking_log.status_problems([proposal]) == []


def test_a_rejected_decision_in_effect_is_a_problem() -> None:
    refused = replace(CORE_RULE, status="rejected", in_effect="yes")

    assert speaking_log.status_problems([refused]) == [
        "D-001 is in effect, but the core team lead has not agreed"
    ]


def test_a_decision_without_a_check_must_say_why() -> None:
    unguarded = replace(CORE_RULE, check="")

    assert speaking_log.status_problems([unguarded]) == [
        "D-001 has no check and no reason for that"
    ]


# The links between an old record and a new one


def test_our_records_name_each_other() -> None:
    assert speaking_log.link_problems(read_records()) == []


def test_an_old_record_must_name_its_successor() -> None:
    old = Record(id="D-003", title="Only notes.", status="replaced")
    new = Record("D-004", "Approved replies.", "accepted", replaces="D-003")

    assert speaking_log.link_problems([old, new]) == ["D-003 does not name D-004"]


def test_a_successor_that_does_not_exist_is_reported() -> None:
    old = Record("D-003", "Only notes.", "replaced", replaced_by="D-099")

    assert "D-099 does not exist" in speaking_log.link_problems([old])


def test_a_new_record_must_name_what_it_replaces() -> None:
    old = Record("D-003", "Only notes.", "replaced", replaced_by="D-004")
    new = Record(id="D-004", title="Approved replies.", status="accepted")

    assert speaking_log.link_problems([old, new]) == ["D-004 does not name D-003"]
