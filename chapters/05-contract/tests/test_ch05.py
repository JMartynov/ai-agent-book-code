"""Chapter 5: shared checks find broken promises that types and methods cannot show."""

from __future__ import annotations

import contextlib

import pytest
from ch05 import setups
from ch05.alpha import AlphaDesk
from ch05.contract import NotFound, UnknownOutcome
from ch05.first_gamma import FirstGammaDesk
from ch05.gamma import GammaDesk
from ch05.helpdesk import FakeHelpdesk
from ch05.kims_check import kims_check
from ch05.shape_check import has_all_methods
from ch05.suite import CannotCheck, accepted, run

# Before the shared checks


def test_a_colleague_reads_a_note_with_a_hole() -> None:
    desk, helpdesk = setups.first_gamma()

    desk.add_internal_note("T1", "k1", "Connect to <your-host> & try again")

    assert helpdesk.screen("T1") == ["Connect to & try again"]


def test_the_first_connector_has_all_methods() -> None:
    desk, _ = setups.first_gamma()

    assert has_all_methods(desk)


def test_a_missing_method_is_noticed() -> None:
    assert not has_all_methods(object())


def test_kims_own_test_passes_for_the_first_connector() -> None:
    assert kims_check(*setups.first_gamma())


# The shared checks


@pytest.mark.parametrize(
    ("check", "message"),
    [
        ("the_text_arrives_whole", "a colleague reads ['Connect to & try again']"),
        ("the_same_call_twice_is_one_note", "2 notes after the same call twice"),
        ("a_lost_answer_is_reported", "the answer got lost, and nobody was told"),
        ("a_missing_ticket_has_its_own_error", "KeyError instead of NotFound"),
    ],
)
def test_the_checks_name_each_broken_promise(check: str, message: str) -> None:
    assert run(setups.first_gamma)[check] == message


def test_the_connector_for_plain_text_is_accepted() -> None:
    assert accepted(run(setups.alpha))


def test_the_repaired_connector_is_accepted() -> None:
    assert accepted(run(setups.gamma))


def test_a_skipped_check_is_not_a_pass() -> None:
    class CannotLoseAnAnswer(FakeHelpdesk):
        def lose_next_answer(self) -> None:
            raise CannotCheck

    def setup() -> tuple[GammaDesk, FakeHelpdesk]:
        helpdesk = CannotLoseAnAnswer(shows_html=True)
        return GammaDesk(helpdesk), helpdesk

    results = run(setup)

    assert results["a_lost_answer_is_reported"] == "skipped"
    assert not accepted(results)


def test_a_wrong_imitation_hides_the_lost_words() -> None:
    def setup() -> tuple[FirstGammaDesk, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return FirstGammaDesk(helpdesk), helpdesk

    assert run(setup)["the_text_arrives_whole"] == "kept"


def test_no_results_are_not_a_pass() -> None:
    assert not accepted({})


# Connectors that are broken on purpose


def test_a_connector_that_escapes_for_plain_text_is_found() -> None:
    def setup() -> tuple[GammaDesk, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return GammaDesk(helpdesk), helpdesk

    result = run(setup)["the_text_arrives_whole"]

    assert (
        result == "a colleague reads ['Connect to &lt;your-host&gt; &amp; try again']"
    )


def test_a_connector_that_forgets_known_keys_is_found() -> None:
    class Forgetful(AlphaDesk):
        def add_internal_note(self, ticket: str, key: str, text: str) -> None:
            self._helpdesk.post(ticket, key, text)

    def setup() -> tuple[Forgetful, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return Forgetful(helpdesk), helpdesk

    result = run(setup)["the_same_call_twice_is_one_note"]

    assert result == "2 notes after the same call twice"


def test_a_connector_that_sends_twice_before_it_complains_is_found() -> None:
    class SendsTwiceAndComplains(FirstGammaDesk):
        def add_internal_note(self, ticket: str, key: str, text: str) -> None:
            super().add_internal_note(ticket, key, text)
            raise UnknownOutcome(key)

    def setup() -> tuple[SendsTwiceAndComplains, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=True)
        return SendsTwiceAndComplains(helpdesk), helpdesk

    result = run(setup)["a_lost_answer_is_reported"]

    assert result == "2 notes after a lost answer"


def test_a_connector_that_cannot_find_its_note_is_found() -> None:
    class Blind(AlphaDesk):
        def has_note(self, ticket: str, key: str) -> bool:
            return False

    def setup() -> tuple[Blind, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return Blind(helpdesk), helpdesk

    result = run(setup)["a_lost_answer_is_reported"]

    assert result == "the note is stored, and has_note does not find it"


def test_a_connector_that_ignores_a_missing_ticket_is_found() -> None:
    class SaysNothing(AlphaDesk):
        def add_internal_note(self, ticket: str, key: str, text: str) -> None:
            with contextlib.suppress(NotFound):
                super().add_internal_note(ticket, key, text)

    def setup() -> tuple[SaysNothing, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return SaysNothing(helpdesk), helpdesk

    result = run(setup)["a_missing_ticket_has_its_own_error"]

    assert result == "no error for a ticket that does not exist"


def test_an_unexpected_error_does_not_end_the_other_checks() -> None:
    class NeverFinds(AlphaDesk):
        def has_note(self, ticket: str, key: str) -> bool:
            raise RuntimeError

    def setup() -> tuple[NeverFinds, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return NeverFinds(helpdesk), helpdesk

    results = run(setup)

    last = results["a_missing_ticket_has_its_own_error"]
    assert results["the_text_arrives_whole"] == "unexpected RuntimeError"
    assert last == "RuntimeError instead of NotFound"


def test_an_unfinished_connector_is_not_only_skipped() -> None:
    class Unfinished(AlphaDesk):
        def add_internal_note(self, ticket: str, key: str, text: str) -> None:
            raise NotImplementedError

    def setup() -> tuple[Unfinished, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return Unfinished(helpdesk), helpdesk

    result = run(setup)["the_text_arrives_whole"]

    assert result == "unexpected NotImplementedError"


def test_a_cut_text_is_not_found() -> None:
    class CutsLongTexts(AlphaDesk):
        def add_internal_note(self, ticket: str, key: str, text: str) -> None:
            super().add_internal_note(ticket, key, text[:200])

    def setup() -> tuple[CutsLongTexts, FakeHelpdesk]:
        helpdesk = FakeHelpdesk(shows_html=False)
        return CutsLongTexts(helpdesk), helpdesk

    assert accepted(run(setup))


# The imitation


def test_a_web_page_ignores_a_line_break_in_the_text() -> None:
    helpdesk = FakeHelpdesk(shows_html=True)

    helpdesk.post("T1", "k1", "one\ntwo")

    assert helpdesk.screen("T1") == ["one two"]


def test_a_web_page_begins_a_new_line_at_br() -> None:
    helpdesk = FakeHelpdesk(shows_html=True)

    helpdesk.post("T1", "k1", "one<br>two")

    assert helpdesk.screen("T1") == ["one\ntwo"]


# The repaired connector


def test_a_missing_ticket_is_refused() -> None:
    desk, _ = setups.gamma()

    with pytest.raises(NotFound):
        desk.add_internal_note("T9", "k1", "Hello")


def test_a_known_key_keeps_the_first_text() -> None:
    desk, helpdesk = setups.gamma()
    desk.add_internal_note("T1", "k1", "first")

    desk.add_internal_note("T1", "k1", "second")

    assert helpdesk.screen("T1") == ["first"]


def test_a_lost_answer_is_reported_after_the_note_was_stored() -> None:
    desk, helpdesk = setups.gamma()
    helpdesk.lose_next_answer()

    with pytest.raises(UnknownOutcome):
        desk.add_internal_note("T1", "k1", "Hello")

    assert helpdesk.screen("T1") == ["Hello"]
