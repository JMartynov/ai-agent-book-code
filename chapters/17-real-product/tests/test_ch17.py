"""Chapter 17: only the product can test our idea of the product."""

from __future__ import annotations

import pytest
from ch17.common import differences, surprises
from ch17.connector import add_note_v1, add_note_v2
from ch17.desks import Emulator, NextProduct, Product, TaughtEmulator
from ch17.shared_account import Account, Run, clean_by_title

NOTE = "Great 🙂 Now open the page Users."
COLLEAGUE = "Login test for the training"


def test_the_first_emulator_hides_the_second_note() -> None:
    emulator = Emulator()

    said = add_note_v1(emulator, "m1", NOTE)

    assert said == "stored"
    assert len(emulator.notes) == 1


def test_the_first_connector_writes_twice_into_the_product() -> None:
    product = Product()

    said = add_note_v1(product, "m1", NOTE)

    assert said == "failed"
    assert len(product.notes) == 2


def test_the_taught_emulator_shows_the_second_note() -> None:
    emulator = TaughtEmulator()

    add_note_v1(emulator, "m1", NOTE)

    assert len(emulator.notes) == 2


def test_a_changed_text_is_not_written_again() -> None:
    product = Product()

    said = add_note_v2(product, "m1", NOTE)

    assert said == "stored, but changed"
    assert len(product.notes) == 1


def test_a_note_that_is_not_found_is_unknown() -> None:
    class Forgetful(Emulator):
        def find_note(self, mark: str) -> str | None:
            return None

    assert add_note_v2(Forgetful(), "m1", NOTE) == "unknown"


def test_the_same_questions_find_where_the_emulator_is_wrong() -> None:
    found = differences(Emulator, Product)

    assert found == ["an emoji", "spaces at the end"]


def test_a_taught_difference_disappears() -> None:
    assert differences(TaughtEmulator, Product) == ["spaces at the end"]


def test_an_unchanged_note_is_reported_as_stored() -> None:
    assert add_note_v2(Product(), "m1", "All good.") == "stored"


def test_a_difference_that_is_written_down_is_no_surprise() -> None:
    assert surprises(TaughtEmulator, Product) == []


def test_the_next_version_brings_a_surprise() -> None:
    assert surprises(TaughtEmulator, NextProduct) == ["new: a long text"]


def test_a_known_question_with_another_answer_is_a_surprise() -> None:
    class LosesEverything(Product):
        def stored(self, text: str) -> str:
            return {"All good.  ": ""}.get(text, super().stored(text))

    assert surprises(TaughtEmulator, LosesEverything) == ["new: spaces at the end"]


def test_a_known_difference_that_has_vanished_is_a_surprise() -> None:
    assert surprises(Product, Product) == ["no longer there: spaces at the end"]


def test_cleaning_by_title_deletes_the_ticket_of_a_colleague() -> None:
    account = Account({7: COLLEAGUE}, last=7)

    clean_by_title(account, "Login test")

    assert account.tickets == {}


def test_only_the_objects_of_the_run_are_deleted() -> None:
    account = Account({7: COLLEAGUE}, last=7)
    run = Run(account, "run-31")
    run.create("Login test")

    problems = run.clean()

    assert problems == []
    assert account.tickets == {7: COLLEAGUE}


def test_an_object_that_lost_its_mark_stays_with_a_report() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.tickets[1] = "Renamed by somebody"

    problems = run.clean()

    assert problems == ["[run-31-1]: created 1, found []"]
    assert 1 in account.tickets


def test_a_create_without_an_answer_is_found_by_its_mark() -> None:
    account = Account(lose_answer=True)
    run = Run(account, "run-31")
    with pytest.raises(TimeoutError):
        run.create("Login test")

    problems = run.clean()

    assert problems == []
    assert account.tickets == {}


def test_a_lost_create_is_reported() -> None:
    account = Account(lose_answer=True)
    run = Run(account, "run-31")
    with pytest.raises(TimeoutError):
        run.create("Login test")
    account.tickets.clear()

    problems = run.clean()

    assert problems == ["[run-31-1]: created None, found []"]


def test_a_ticket_that_somebody_deleted_is_reported() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.tickets.clear()

    problems = run.clean()

    assert problems == ["[run-31-1]: created 1, found []"]


def test_a_copy_of_our_ticket_stops_the_cleaning() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.create(account.tickets[1])

    problems = run.clean()

    assert problems == ["[run-31-1]: created 1, found [1, 2]"]
    assert list(account.tickets) == [1, 2]


def test_a_copy_that_is_left_is_not_deleted() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.create(account.tickets[1])
    del account.tickets[1]

    problems = run.clean()

    assert problems == ["[run-31-1]: created 1, found [2]"]
    assert list(account.tickets) == [2]


def test_two_tickets_of_a_run_are_deleted() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    run.create("Login test")

    problems = run.clean()

    assert problems == []
    assert account.tickets == {}


def test_the_ticket_of_another_run_stays() -> None:
    account = Account()
    Run(account, "run-30").create("Login test")
    run = Run(account, "run-31")
    run.create("Login test")

    run.clean()

    assert account.tickets == {1: "Login test [run-30-1]"}
