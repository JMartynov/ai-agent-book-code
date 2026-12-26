"""What the example of chapter 28 promises."""

from __future__ import annotations

from ch28.checks import problems
from ch28.contract import Capabilities
from ch28.core import add_note, careful_add_note
from ch28.desks import FirstDesk, RepairedFirstDesk, RepairedSecondDesk, SecondDesk


def test_the_first_core_works_with_the_first_helpdesk() -> None:
    desk = FirstDesk()
    seen = desk.version()
    desk.is_opened()

    assert add_note(desk, seen, "✔ restart") == "stored"
    assert desk.note() == "✔ restart"


def test_a_colleague_who_only_looks_stops_the_first_core() -> None:
    desk = SecondDesk()
    seen = desk.version()
    desk.is_opened()

    assert add_note(desk, seen, "Hello") == "stopped, the ticket has changed"


def test_the_first_core_reports_a_damaged_note_as_stored() -> None:
    desk = SecondDesk()

    assert add_note(desk, desk.version(), "✔ restart ✘ driver") == "stored"
    assert desk.note() == " restart  driver"


def test_a_version_from_the_content_ignores_a_colleague_who_only_looks() -> None:
    desk = RepairedSecondDesk()
    seen = desk.version()
    desk.is_opened()

    assert add_note(desk, seen, "Hello") == "stored"


def test_a_version_from_the_content_sees_a_real_change() -> None:
    desk = RepairedSecondDesk()
    seen = desk.version()
    desk.set_field("status", "closed")

    assert add_note(desk, seen, "Hello") == "stopped, the ticket has changed"


def test_the_careful_core_does_not_write_what_would_be_lost() -> None:
    desk = RepairedSecondDesk()

    result = careful_add_note(desk, desk.version(), "✔ restart")

    assert result == "not stored, this helpdesk loses ✔"
    assert desk.note() == ""


def test_an_older_connector_needs_no_change_for_the_new_capability() -> None:
    assert FirstDesk.capabilities == Capabilities(loses=frozenset())


def test_the_checks_find_two_problems_in_the_second_connector() -> None:
    assert problems(SecondDesk) == [
        "opening the ticket looks like a change",
        "✔ ✘ is lost, and nobody is told",
    ]


def test_the_checks_find_an_old_problem_in_the_first_connector() -> None:
    assert problems(FirstDesk) == ["a field was ignored, and the answer was yes"]


def test_both_repaired_connectors_pass() -> None:
    assert problems(RepairedFirstDesk) == []
    assert problems(RepairedSecondDesk) == []


def test_a_version_from_the_content_sees_a_new_note() -> None:
    desk = RepairedSecondDesk()
    seen = desk.version()
    desk.add_note("A colleague was faster.")

    assert add_note(desk, seen, "Hello") == "stopped, the ticket has changed"


def test_the_repaired_first_helpdesk_still_changes_a_known_field() -> None:
    desk = RepairedFirstDesk()

    assert desk.set_field("status", "closed")
    assert desk.field("status") == "closed"
