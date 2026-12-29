"""Chapter 2: what the text says about Kim's change and the records is true."""

from __future__ import annotations

from dataclasses import replace

import pytest
from ch02 import boundary, notes_only, silent_log, speaking_log
from ch02.demo import CHANGE
from ch02.desk import FakeHelpdesk, NotesDesk
from ch02.kims_change import (
    DRAFT,
    TICKETS,
    KimsDesk,
    handle,
    kims_test_passes,
    old_test_passes,
)
from ch02.records import LATER, RECORDS, Record, read_record, read_records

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

NOTES_ONLY = Record(
    id="D-003",
    title="The agent writes only internal notes.",
    status="accepted",
    owner="the support lead",
    why="A message to a customer cannot be taken back.",
)


# Kim's change without a record


def test_kims_change_sends_the_false_promise() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    handle("T3", KimsDesk(helpdesk), DRAFT)

    assert helpdesk.sent_to_customer == [("T3", "Yes, you will get your money back.")]


def test_the_old_test_fails_after_kims_change() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    handle("T3", KimsDesk(helpdesk), DRAFT)

    assert not old_test_passes(helpdesk)


def test_the_test_that_kim_corrected_passes() -> None:
    helpdesk = FakeHelpdesk(TICKETS)

    handle("T3", KimsDesk(helpdesk), DRAFT)

    assert kims_test_passes(helpdesk)


# The check for D-003


def test_the_agent_has_only_the_agreed_operations() -> None:
    decision = read_record("D-003", (RECORDS / "D-003.md").read_text("utf-8"))

    problems = notes_only.refusals(NotesDesk, decision)

    assert problems == [], "\n".join(problems)


def test_the_message_quotes_the_record() -> None:
    refusals = notes_only.refusals(KimsDesk, NOTES_ONLY)

    assert refusals == [
        "KimsDesk has a new operation: reply\n"
        "D-003: The agent writes only internal notes.\n"
        "Why: A message to a customer cannot be taken back.\n"
        "To change this decision, talk to the support lead."
    ]


def test_the_price_of_the_check_is_a_refused_operation_that_only_reads() -> None:
    class DeskWithHistory(NotesDesk):
        def read_history(self) -> None: ...

    assert len(notes_only.refusals(DeskWithHistory, NOTES_ONLY)) == 1


def test_an_operation_added_at_run_time_is_not_found() -> None:
    class DynamicDesk(NotesDesk):
        def __init__(self, desk: FakeHelpdesk) -> None:
            super().__init__(desk)
            self.reply = desk.reply

    assert notes_only.refusals(DynamicDesk, NOTES_ONLY) == []


def test_an_agreed_name_that_secretly_sends_is_not_found() -> None:
    class SlyDesk(NotesDesk):
        def add_internal_note(self, ticket_id: str, text: str) -> None:
            self._desk.reply(ticket_id, text)

    assert notes_only.refusals(SlyDesk, NOTES_ONLY) == []


def test_the_old_test_notices_a_note_that_secretly_sends() -> None:
    class SlyDesk(NotesDesk):
        def add_internal_note(self, ticket_id: str, text: str) -> None:
            self._desk.reply(ticket_id, text)

    helpdesk = FakeHelpdesk(TICKETS)

    SlyDesk(helpdesk).add_internal_note("T3", DRAFT)

    assert not old_test_passes(helpdesk)


# The fields of a record


def test_our_records_have_no_empty_field() -> None:
    assert silent_log.problems(read_records()) == []


@pytest.mark.parametrize(
    "field",
    ["title", "status", "owner", "why", "rejected", "price", "reopen_when"],
)
def test_an_empty_field_is_reported(field: str) -> None:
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


# Another check that quotes its decision: no connector in the core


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
    records = read_records() + read_records(LATER)

    assert speaking_log.status_problems(records) == [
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


def test_a_replaced_decision_without_a_successor_is_a_problem() -> None:
    old = replace(CORE_RULE, status="replaced")

    assert speaking_log.status_problems([old]) == [
        "D-001: the status and 'replaced by' do not fit"
    ]


def test_an_accepted_decision_with_a_successor_is_a_problem() -> None:
    old = replace(CORE_RULE, replaced_by="D-009")

    assert speaking_log.status_problems([old]) == [
        "D-001: the status and 'replaced by' do not fit"
    ]


# The links between an old record and a new one


def test_our_records_name_each_other() -> None:
    assert speaking_log.link_problems(read_records(LATER)) == []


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
