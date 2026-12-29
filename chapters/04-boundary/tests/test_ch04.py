"""Chapter 4: the core asks what a helpdesk can do, never which one it is."""

from __future__ import annotations

from pathlib import Path

import pytest
from ch04 import after, before, core, named_core
from ch04.desks import INSTALLED, AlphaDesk, BetaDesk, GammaDesk
from ch04.guard import names_in
from ch04.interface import Capabilities
from ch04.loader import Settings, load
from ch04.places import TeamList

TEXT = "Be careful."


# The core that asks for a name


def test_the_named_core_puts_a_warning_into_the_list_of_another_team() -> None:
    gamma, ines = GammaDesk(), TeamList("Ines's team")

    named_core.place_for(gamma, ines)("T7", TEXT)

    assert ines.lines == ["T7: Be careful."]
    assert gamma.helpdesk.colleagues_read == []


def test_the_first_run_shows_the_warning_in_the_wrong_list(
    capsys: pytest.CaptureFixture[str],
) -> None:
    before.main()

    assert capsys.readouterr().out.endswith("Gamma  the list of Ines's team\n")


# The core that asks for a capability


def test_the_second_run_shows_an_internal_note(
    capsys: pytest.CaptureFixture[str],
) -> None:
    after.main()

    assert capsys.readouterr().out.endswith("Gamma  an internal note\n")


@pytest.mark.parametrize("desk", [AlphaDesk(), GammaDesk()])
def test_an_internal_note_is_read_only_by_colleagues(desk: AlphaDesk) -> None:
    core.place_for(desk, None)("T7", TEXT)

    assert desk.helpdesk.colleagues_read == ["T7: Be careful."]
    assert desk.helpdesk.customer_reads == []


def test_without_internal_notes_the_text_goes_to_the_list_of_the_team() -> None:
    beta, ines = BetaDesk(), TeamList("Ines's team")

    core.place_for(beta, ines)("T7", TEXT)

    assert ines.lines == ["T7: Be careful."]
    assert beta.helpdesk.customer_reads == []


def test_a_helpdesk_without_internal_notes_refuses_to_write_one() -> None:
    beta = BetaDesk()

    with pytest.raises(NotImplementedError):
        beta.add_internal_note("T7", TEXT)

    assert beta.helpdesk.customer_reads == []


def test_without_any_place_for_its_texts_the_core_refuses() -> None:
    with pytest.raises(core.NoPlace, match="no internal notes, and no list is set"):
        core.place_for(BetaDesk(), None)


class DeltaDesk:
    """A helpdesk that did not exist when the core was written."""

    def __init__(self) -> None:
        self.notes: dict[str, str] = {}

    def capabilities(self) -> Capabilities:
        return Capabilities(internal_notes=True)

    def add_internal_note(self, ticket: str, text: str) -> None:
        self.notes[ticket] = text


def test_a_new_helpdesk_needs_no_change_in_the_core() -> None:
    delta = DeltaDesk()

    core.place_for(delta, None)("T7", TEXT)

    assert delta.notes == {"T7": TEXT}


def test_a_connector_that_claims_too_much_is_believed() -> None:
    class BoastfulDesk(BetaDesk):
        def capabilities(self) -> Capabilities:
            return Capabilities(internal_notes=True)

        def add_internal_note(self, ticket: str, text: str) -> None:
            self.helpdesk.comment(ticket, text, hidden=False)

    desk = BoastfulDesk()

    core.place_for(desk, None)("T7", TEXT)

    assert desk.helpdesk.customer_reads == ["T7: Be careful."]


# The guard


def test_the_core_names_no_helpdesk() -> None:
    source = Path(core.__file__).read_text("utf-8")

    problems = names_in(source, list(INSTALLED))

    assert problems == [], "\n".join(problems)


def test_the_guard_finds_the_name_in_the_first_core() -> None:
    source = Path(named_core.__file__).read_text("utf-8")

    first, *_ = names_in(source, ["Alpha"])

    assert 'names a helpdesk: if desk.name == "Alpha":' in first


def test_the_guard_reads_comments_too() -> None:
    assert len(names_in("# only for Beta", ["Beta"])) == 1


def test_the_guard_misses_an_assumption_without_a_name() -> None:
    source = "if ticket.isdigit(): return desk.add_internal_note"

    assert names_in(source, ["Alpha"]) == []


def test_the_guard_raises_a_false_alarm_for_a_similar_word() -> None:
    assert len(names_in("# in the order of the alphabet", ["Alpha"])) == 1


# Choosing a connector


def new_alpha(settings: Settings) -> AlphaDesk:
    return AlphaDesk()


def test_a_start_without_a_name_is_refused() -> None:
    with pytest.raises(ValueError, match="No helpdesk is configured"):
        load("", {"alpha": new_alpha}, {})


def test_an_unknown_name_lists_what_is_installed() -> None:
    with pytest.raises(ValueError, match="Installed: alpha"):
        load("alfa", {"alpha": new_alpha}, {})


def test_settings_reach_the_connector_unchanged() -> None:
    received: list[Settings] = []
    settings = {"region": "north", "unknown to the core": None}

    def connector(given: Settings) -> AlphaDesk:
        received.append(given)
        return AlphaDesk()

    load("alpha", {"alpha": connector}, settings)

    assert received == [settings]
