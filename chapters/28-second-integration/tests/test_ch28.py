"""Chapter 28: a surprise in one system is a question for every system."""

from __future__ import annotations

from ch28.checks import CHECKS, FIRST_CHECKS, verdict
from ch28.contract import Capabilities
from ch28.core import first_write_note, write_note
from ch28.desks import (
    AlphaDesk,
    Connector,
    DeltaDesk,
    FakeHelpdesk,
    FirstAlphaDesk,
    FirstDeltaDesk,
    FirstGammaDesk,
    GammaDesk,
)
from ch28.texts import DRAFT


def test_the_first_core_reports_a_note_without_its_marks_as_stored() -> None:
    desk = FirstDeltaDesk()

    result = first_write_note(desk, DRAFT)

    assert result == "stored"
    assert desk.note() == " Restart the service\n Install a new driver"


def test_the_first_checks_accept_a_helpdesk_that_loses_marks() -> None:
    assert verdict(FirstDeltaDesk, FIRST_CHECKS) == "accepted"


def test_only_the_log_of_one_connector_knows_about_lost_signs() -> None:
    desk = FirstAlphaDesk()

    result = first_write_note(desk, "Great 🙂")

    assert result == "stored"
    assert desk.log == ["stored, but changed"]


def test_an_old_connector_says_that_it_loses_nothing() -> None:
    assert FirstAlphaDesk().capabilities() == Capabilities(loses=frozenset())


def test_the_new_check_finds_the_loss_in_the_new_connector() -> None:
    result = verdict(FirstDeltaDesk, CHECKS)

    assert result == "loses ✔ ✘ and does not say so"


def test_the_new_check_finds_the_loss_in_an_old_connector() -> None:
    result = verdict(FirstAlphaDesk, CHECKS)

    assert result == "loses 🙂 and does not say so"


def test_a_second_new_check_finds_an_old_fault_that_nobody_had_noticed() -> None:
    result = verdict(FirstGammaDesk, CHECKS)

    assert result == "ignores the field 'tags' and says that it is set"


def test_the_repaired_connectors_are_accepted() -> None:
    assert verdict(AlphaDesk, CHECKS) == "accepted"
    assert verdict(GammaDesk, CHECKS) == "accepted"
    assert verdict(DeltaDesk, CHECKS) == "accepted"


def test_the_repaired_gamma_still_changes_a_known_field() -> None:
    desk = GammaDesk()

    assert desk.set_field("status", "closed")
    assert desk.field("status") == "closed"


def test_words_take_the_place_of_marks_that_would_be_lost() -> None:
    desk = DeltaDesk()

    result = write_note(desk, DRAFT)

    assert result == "stored"
    assert desk.note() == "Do: Restart the service\nDo not: Install a new driver"


def test_marks_stay_where_the_helpdesk_keeps_them() -> None:
    desk = AlphaDesk()

    write_note(desk, DRAFT)

    assert desk.note() == DRAFT


def test_a_smiling_face_may_simply_go() -> None:
    desk = AlphaDesk()

    result = write_note(desk, "Great 🙂")

    assert result == "stored"
    assert desk.note() == "Great "


def test_a_loss_that_nobody_has_declared_is_still_reported_as_stored() -> None:
    desk = Connector(FakeHelpdesk(drops="⚠"))

    result = write_note(desk, "⚠ Install a new driver")

    assert result == "stored"
    assert desk.note() == " Install a new driver"


def test_the_check_from_chapter_5_refuses_a_helpdesk_that_swallows_words() -> None:
    class WebPage(FakeHelpdesk):
        def post(self, text: str) -> None:
            super().post(text.replace("<your-host>", ""))

    result = verdict(lambda: Connector(WebPage()), FIRST_CHECKS)

    assert result == "a part of the text is missing"


def test_a_sign_that_the_core_does_not_know_stops_the_note() -> None:
    class NoArrows(Connector):
        def capabilities(self) -> Capabilities:
            return Capabilities(loses=frozenset("➜"))

    desk = NoArrows(FakeHelpdesk(drops="➜"))

    result = write_note(desk, "Users ➜ Add")

    assert result == "not stored, this helpdesk loses ➜"
    assert desk.note() == ""


def test_none_of_the_checks_notices_a_helpdesk_that_cuts_a_long_note() -> None:
    class ShortHelpdesk(FakeHelpdesk):
        def post(self, text: str) -> None:
            super().post(text[:200])

    assert verdict(lambda: Connector(ShortHelpdesk()), CHECKS) == "accepted"
