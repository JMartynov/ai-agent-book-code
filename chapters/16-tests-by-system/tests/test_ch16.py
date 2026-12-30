"""Chapter 16: each kind of failure needs a test that can see it."""

from __future__ import annotations

from ch16.before import TICKET
from ch16.break_it import RULES, accepted, verdicts
from ch16.example_tests import connector_works, rule_works, tools_work
from ch16.fitting_tests import (
    changed_tools,
    damage,
    difference,
    hits,
    leak,
    notes_after_a_lost_answer,
    random_texts,
)
from ch16.rule import mask, new_mask, old_mask
from ch16.tools import NOW, SAVED

TEXTS = random_texts(2_000, seed=16)


# Examples


def test_examples_accept_each_broken_part() -> None:
    assert rule_works(new_mask)
    assert connector_works()
    assert tools_work()


def test_the_new_rule_misses_a_number_before_a_full_stop() -> None:
    assert "123456" in new_mask(TICKET)
    assert "123456" not in old_mask(TICKET)


# Random texts


def test_random_texts_find_where_the_two_rules_differ() -> None:
    assert difference(old_mask, new_mask, TEXTS) == ",123456"


def test_two_equal_rules_have_no_difference() -> None:
    assert difference(old_mask, old_mask, TEXTS) is None


def test_the_random_texts_contain_the_thing_we_look_for() -> None:
    assert hits(old_mask, TEXTS) > 100


def test_the_same_seed_gives_the_same_texts() -> None:
    assert random_texts(50, seed=1) == random_texts(50, seed=1)
    assert random_texts(50, seed=1) != random_texts(50, seed=2)


# Statements that must always hold


def test_a_comparison_accepts_a_mistake_that_both_rules_make() -> None:
    assert difference(old_mask, new_mask, ["x123456"]) is None
    assert leak(old_mask, ["x123456"]) == "x123456"


def test_a_statement_that_must_hold_finds_the_old_mistake() -> None:
    assert leak(old_mask, TEXTS) == "x123456"


def test_a_rule_that_deletes_everything_shows_no_number() -> None:
    assert leak(lambda text: "", TEXTS) is None


def test_the_second_statement_refuses_a_rule_that_deletes_everything() -> None:
    assert damage(lambda text: "", TEXTS) is not None


def test_the_second_statement_refuses_a_rule_that_hides_a_short_number() -> None:
    assert damage(RULES["hides every number"], TEXTS) == "443"


def test_the_repaired_rule_differs_from_the_old_one() -> None:
    assert difference(old_mask, mask, TEXTS) is not None


def test_the_repaired_rule_keeps_both_statements() -> None:
    assert leak(mask, TEXTS) is None
    assert damage(mask, TEXTS) is None


def test_the_repaired_rule_hides_the_number_in_the_ticket() -> None:
    assert mask(TICKET) == "My order is [order]. Where is my licence?"


def test_the_repaired_rule_also_hides_a_longer_number() -> None:
    assert mask("Call 12345678") == "Call [order]"


def test_nobody_has_asked_for_a_number_with_a_space_in_it() -> None:
    assert mask("My order is 123 456") == "My order is 123 456"


# Other parts fail in other ways


def test_a_lost_answer_shows_the_second_note() -> None:
    assert notes_after_a_lost_answer() == 2


def test_a_changed_description_is_reported() -> None:
    assert changed_tools(SAVED, NOW) == ["write_note(topic, text)"]


def test_a_renamed_argument_is_reported_twice() -> None:
    before = {"find(ticket_id)": "Finds."}
    after = {"find(number)": "Finds."}

    assert changed_tools(before, after) == ["find(number)", "find(ticket_id)"]


# Can the tests fail?


def test_only_the_repaired_rule_passes_every_test() -> None:
    assert accepted() == ["the repaired rule"]


def test_each_test_refuses_at_least_one_broken_rule() -> None:
    examples, number, rest = zip(*map(verdicts, RULES.values()), strict=True)

    assert "RED" in examples
    assert "RED" in number
    assert "RED" in rest
