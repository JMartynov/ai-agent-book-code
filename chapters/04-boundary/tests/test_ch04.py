"""Chapter 4: the core asks what a helpdesk can do, never which one it is."""

from __future__ import annotations

import pytest
from ch04 import core, named_core
from ch04.desks import AlphaDesk, BetaDesk, Capabilities, GammaDesk
from ch04.loader import Settings, load

TEXT = "Be careful."


# The first core


def test_the_named_core_shows_an_internal_note_to_a_customer() -> None:
    gamma = GammaDesk()

    result = named_core.warn(gamma, "T1", TEXT)

    assert (result, gamma.customer_reads) == ("written", ["T1: Be careful."])


# The second core


def test_the_core_writes_nothing_without_internal_notes() -> None:
    gamma = GammaDesk()

    result = core.warn(gamma, "T1", TEXT)

    assert result == "blocked: this helpdesk has no internal notes"
    assert (gamma.staff_reads, gamma.customer_reads) == ([], [])


@pytest.mark.parametrize("desk", [AlphaDesk(), BetaDesk()])
def test_the_core_writes_a_note_that_only_staff_can_read(desk: AlphaDesk) -> None:
    core.warn(desk, "T1", TEXT)

    assert (desk.staff_reads, desk.customer_reads) == (["T1: Be careful."], [])


class DeltaDesk:
    """A helpdesk that did not exist when the core was written."""

    def __init__(self) -> None:
        self.notes: dict[str, str] = {}

    def capabilities(self) -> Capabilities:
        return Capabilities(internal_notes=True)

    def write(self, ticket: str, text: str) -> None:
        self.notes[ticket] = text


def test_a_new_desk_needs_no_change_in_the_core() -> None:
    delta = DeltaDesk()

    core.warn(delta, "T1", TEXT)

    assert delta.notes == {"T1": TEXT}


def test_a_desk_that_claims_too_much_is_believed() -> None:
    class BoastfulDesk(GammaDesk):
        def capabilities(self) -> Capabilities:
            return Capabilities(internal_notes=True)

    desk = BoastfulDesk()

    core.warn(desk, "T1", TEXT)

    assert desk.customer_reads == ["T1: Be careful."]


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
