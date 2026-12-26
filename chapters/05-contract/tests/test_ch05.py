"""Chapter 5: the suite finds broken promises that the shape check cannot see."""

from __future__ import annotations

import pytest
from ch05.careless_desk import CarelessDesk
from ch05.contract import NotFound, UnknownOutcome
from ch05.good_desk import GoodDesk
from ch05.shape_check import has_all_methods
from ch05.suite import accepted, run

# The first check


def test_the_shape_check_accepts_the_careless_desk() -> None:
    assert has_all_methods(CarelessDesk)


def test_the_shape_check_notices_a_missing_method() -> None:
    assert not has_all_methods(object)


# The suite


def test_the_good_desk_passes_every_check() -> None:
    assert accepted(run(GoodDesk))


@pytest.mark.parametrize(
    ("check", "message"),
    [
        ("one_note_after_a_repeated_call", "2 notes stored after the same call twice"),
        ("text_comes_back", "staff read 'Connect to  & try again'"),
        ("missing_ticket_has_its_own_error", "unexpected KeyError"),
    ],
)
def test_the_suite_names_a_broken_promise(check: str, message: str) -> None:
    assert run(CarelessDesk)[check] == message


def test_a_good_desk_that_forgets_known_keys_is_found() -> None:
    class Forgetful(GoodDesk):
        def add_note(self, ticket: str, key: str, text: str) -> None:
            self._stored[ticket].setdefault(key, []).append(text)

    result = run(Forgetful)["one_note_after_a_repeated_call"]

    assert result == "2 notes stored after the same call twice"


def test_a_lost_answer_that_nobody_reports_is_found() -> None:
    result = run(CarelessDesk)["one_note_after_a_lost_answer"]

    assert result == "the answer was lost, and nobody was told"


def test_a_second_note_after_a_lost_answer_is_found() -> None:
    class SendsTwiceAndReports(CarelessDesk):
        def add_note(self, ticket: str, key: str, text: str) -> None:
            super().add_note(ticket, key, text)
            raise UnknownOutcome(key)

    result = run(SendsTwiceAndReports)["one_note_after_a_lost_answer"]

    assert result == "2 notes stored after a lost answer"


def test_a_skipped_check_is_not_a_pass() -> None:
    def not_ready(lose_answer: bool) -> GoodDesk:
        raise NotImplementedError

    results = run(not_ready)

    assert set(results.values()) == {"skipped"}
    assert not accepted(results)


def test_no_results_are_not_a_pass() -> None:
    assert not accepted({})


# The good desk


def test_a_missing_ticket_is_refused() -> None:
    with pytest.raises(NotFound):
        GoodDesk().add_note("T9", "k1", "Hello")


def test_the_notes_of_a_missing_ticket_are_refused_too() -> None:
    with pytest.raises(NotFound):
        GoodDesk().notes("T9")


def test_a_lost_answer_is_reported_after_the_note_was_stored() -> None:
    desk = GoodDesk(lose_answer=True)

    with pytest.raises(UnknownOutcome):
        desk.add_note("T1", "k1", "Hello")

    assert desk.notes("T1") == {"k1": ["Hello"]}
