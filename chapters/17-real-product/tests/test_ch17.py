"""Chapter 17: only the product can test our idea of the product."""

from __future__ import annotations

import pytest
from ch17.common import differences
from ch17.connector import add_note_v1, add_note_v2
from ch17.desks import Emulator, OldProduct, Product
from ch17.shared_account import Account, Run, clean_by_title

THANKS = "Danke, gut 🙂"
COLLEAGUE = "Login test for the training"


def test_the_polite_emulator_hides_the_second_write() -> None:
    emulator, product = Emulator(), Product()

    assert add_note_v1(emulator, "m1", THANKS) == "stored"
    assert add_note_v1(product, "m1", THANKS) == "failed"
    assert len(product.notes) == 2


def test_a_changed_text_is_not_written_again() -> None:
    product = Product()

    assert add_note_v2(product, "m1", THANKS) == "stored, but changed"
    assert len(product.notes) == 1


def test_a_note_that_is_not_found_is_unknown() -> None:
    class Forgetful(Emulator):
        def find_note(self, mark: str) -> str | None:
            return None

    assert add_note_v2(Forgetful(), "m1", THANKS) == "unknown"


def test_the_common_questions_find_the_dropped_sign() -> None:
    assert differences(Emulator, Product) == ["a picture sign"]


def test_an_old_version_differs_in_one_more_point() -> None:
    assert differences(Emulator, OldProduct) == ["a picture sign", "a long text"]


def test_an_emulator_that_has_learned_shows_no_difference() -> None:
    class Taught(Emulator):
        def stored(self, text: str) -> str:
            return super().stored(text.replace("🙂", ""))

    assert differences(Taught, Product) == []


def test_cleaning_by_title_deletes_the_ticket_of_a_colleague() -> None:
    account = Account({7: COLLEAGUE}, last=7)

    clean_by_title(account, "Login test")

    assert account.tickets == {}


def test_only_the_objects_of_the_run_are_deleted() -> None:
    account = Account({7: COLLEAGUE}, last=7)
    run = Run(account, "run-31")
    run.create("Login test")

    assert run.clean() == []
    assert account.tickets == {7: COLLEAGUE}


def test_an_object_that_lost_its_mark_stays_with_a_report() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.tickets[1] = "Renamed by somebody"

    assert run.clean() == ["[run-31-1]: created 1, found []"]
    assert 1 in account.tickets


def test_a_create_without_an_answer_is_found_by_its_mark() -> None:
    account = Account(lose_answer=True)
    run = Run(account, "run-31")
    with pytest.raises(TimeoutError):
        run.create("Login test")

    assert run.clean() == []
    assert account.tickets == {}


def test_a_lost_create_is_reported() -> None:
    account = Account(lose_answer=True)
    run = Run(account, "run-31")
    with pytest.raises(TimeoutError):
        run.create("Login test")
    account.tickets.clear()

    assert run.clean() == ["[run-31-1]: created None, found []"]


def test_a_ticket_that_somebody_deleted_is_reported() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.tickets.clear()

    assert run.clean() == ["[run-31-1]: created 1, found []"]


def test_a_copy_of_our_ticket_stops_the_cleaning() -> None:
    account = Account()
    run = Run(account, "run-31")
    run.create("Login test")
    account.create(account.tickets[1])

    assert run.clean() == ["[run-31-1]: created 1, found [1, 2]"]
    assert list(account.tickets) == [1, 2]
