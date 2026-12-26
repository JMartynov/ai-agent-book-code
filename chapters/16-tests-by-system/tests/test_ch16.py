"""Chapter 16: each kind of failure needs a test that can see it."""

from __future__ import annotations

from ch16.example_tests import connector_works, rule_works, tools_work
from ch16.fitting_tests import (
    changed_tools,
    difference,
    hits,
    leak,
    notes_after_a_lost_answer,
    random_texts,
)
from ch16.rule import new_mask, old_mask
from ch16.tools import NOW, SAVED

TEXTS = random_texts(2_000, seed=16)


def test_one_example_accepts_each_broken_part() -> None:
    assert rule_works()
    assert connector_works()
    assert tools_work()


def test_random_texts_find_the_lost_number() -> None:
    found = difference(old_mask, new_mask, TEXTS)

    assert found is not None
    assert old_mask(found) != new_mask(found)


def test_the_random_texts_contain_the_thing_we_look_for() -> None:
    assert hits(old_mask, TEXTS) > 100


def test_the_same_seed_gives_the_same_texts() -> None:
    assert random_texts(50, seed=1) == random_texts(50, seed=1)
    assert random_texts(50, seed=1) != random_texts(50, seed=2)


def test_two_equal_rules_have_no_difference() -> None:
    assert difference(old_mask, old_mask, TEXTS) is None


def test_an_old_mistake_passes_the_comparison() -> None:
    assert difference(old_mask, old_mask, ["x123456"]) is None
    assert leak(old_mask, ["x123456"]) == "x123456"


def test_a_statement_that_must_hold_finds_the_old_mistake() -> None:
    assert leak(old_mask, TEXTS) is not None


def test_a_rule_that_hides_all_digits_has_no_leak() -> None:
    assert leak(lambda text: "", TEXTS) is None


def test_a_lost_answer_shows_the_second_note() -> None:
    assert notes_after_a_lost_answer() == 2


def test_a_changed_description_is_reported() -> None:
    assert changed_tools(SAVED, NOW) == ["add_note(ticket_id, text)"]


def test_a_renamed_argument_is_reported_twice() -> None:
    before = {"find(ticket_id)": "Finds."}
    after = {"find(number)": "Finds."}

    assert changed_tools(before, after) == ["find(number)", "find(ticket_id)"]
