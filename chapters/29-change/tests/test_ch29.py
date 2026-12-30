"""Chapter 29: a new version must earn its customers, step by step."""

from __future__ import annotations

import pytest
from ch29.chance import by_chance, only_one_right, stays_hidden
from ch29.replace import choose
from ch29.share import chosen, still_valid, verdict
from ch29.silent import Desk, Runner, silent_run
from ch29.stream import (
    SAVED,
    STREAM,
    Answer,
    Ticket,
    count,
    new_agent,
    old_agent,
    repaired_agent,
)
from ch29.version import version_name

PARTS = {
    "code, connectors, packages": "3f2a",
    "prompt": "Answer in short sentences.",
    "model": "model-2026-06-01",
    "model settings": "answer up to 800 words",
    "tools and their texts": "read_ticket: reads one ticket",
    "rules and limits": "8 reads",
    "checks at run time": "each claim needs an article",
    "articles": "9c1e",
    "search settings": "5 results",
    "form of saved states": "2",
}


def broken(ticket: Ticket) -> Answer:
    raise RuntimeError(f"no connection for ticket {ticket.number}")


# The first way: compare two averages


def test_the_better_average_goes_live() -> None:
    assert choose(old_agent, new_agent, SAVED) is new_agent


def test_the_saved_question_about_the_next_year_is_answered_well() -> None:
    assert Ticket(50, "next year") in SAVED
    assert new_agent(Ticket(50, "next year")) == Answer(50, "right")


def test_the_better_average_hides_false_promises() -> None:
    assert count(new_agent, STREAM, "right") > count(old_agent, STREAM, "right")
    assert count(new_agent, STREAM, "false promise") == 2


def test_the_old_version_never_promises_a_free_year() -> None:
    assert count(old_agent, STREAM, "false promise") == 0


# The silent run


def test_the_silent_version_writes_nothing_into_a_ticket() -> None:
    desk = Desk()
    old, new = Runner(old_agent, set()), Runner(new_agent, set())

    silent_run([Ticket(200, "next year")], old, new, desk)

    assert desk.written == [Answer(200, "right")]


def test_the_silent_version_shows_its_false_promise_to_us() -> None:
    old, new = Runner(old_agent, set()), Runner(new_agent, set())

    unheard = silent_run([Ticket(200, "next year")], old, new, Desk())

    assert unheard == [Answer(200, "false promise")]


def test_with_a_shared_ledger_the_silent_version_sees_nothing() -> None:
    desk = Desk()
    shared = set[int]()
    old, new = Runner(old_agent, shared), Runner(new_agent, shared)

    unheard = silent_run([Ticket(200, "next year")], old, new, desk)

    assert unheard == []
    assert desk.written == [Answer(200, "right")]


def test_a_broken_silent_version_takes_no_draft_away() -> None:
    desk = Desk()
    old, new = Runner(old_agent, set()), Runner(broken, set())

    unheard = silent_run([Ticket(1, "how to"), Ticket(2, "how to")], old, new, desk)

    assert desk.written == [Answer(1, "right"), Answer(2, "right")]
    assert unheard == [Answer(1, "failed"), Answer(2, "failed")]


# How many tickets


def test_an_error_of_two_percent_often_hides_behind_twenty_tickets() -> None:
    assert stays_hidden(0.02, 20) == pytest.approx(0.67, abs=0.01)


def test_twenty_dangerous_questions_show_what_goes_wrong_in_every_fourth() -> None:
    assert stays_hidden(2 / 8, 20) < 0.01


def test_two_promises_in_400_can_hide_behind_150_tickets() -> None:
    assert stays_hidden(2 / 400, 150) == pytest.approx(0.47, abs=0.01)


def test_only_tickets_with_a_difference_are_counted() -> None:
    old = [Answer(1, "right"), Answer(2, "wrong"), Answer(3, "right")]
    new = [Answer(1, "right"), Answer(2, "right"), Answer(3, "false promise")]

    assert only_one_right(old, new) == (1, 1)


def test_four_against_seven_is_often_chance() -> None:
    assert by_chance(4, 7) == pytest.approx(0.55, abs=0.01)


def test_thirty_against_fifty_two_is_rarely_chance() -> None:
    assert by_chance(30, 52) == pytest.approx(0.02, abs=0.005)


# The stop


def test_one_false_promise_is_enough_to_stop() -> None:
    assert verdict([Answer(1, "false promise")]) == "stop: false promise"


def test_an_unknown_kind_of_harm_stops_the_trial() -> None:
    assert verdict([Answer(1, "rude")] * 400) == "stop: ['rude'] has no limit"


def test_a_few_tickets_mean_wait() -> None:
    assert verdict([Answer(1, "right")] * 399) == "wait"


def test_enough_right_answers_mean_go_on() -> None:
    assert verdict([Answer(1, "right")] * 400) == "go on"


def test_too_many_wrong_answers_mean_stop() -> None:
    answers = [Answer(1, "right")] * 359 + [Answer(2, "wrong")] * 41

    assert verdict(answers) == "stop: wrong"


def test_one_wrong_answer_in_ten_is_still_allowed() -> None:
    answers = [Answer(1, "right")] * 360 + [Answer(2, "wrong")] * 40

    assert verdict(answers) == "go on"


def test_more_failures_than_allowed_mean_stop() -> None:
    answers = [Answer(1, "right")] * 395 + [Answer(1, "failed")] * 5

    assert verdict(answers) == "stop: failed"


def test_the_repaired_version_passes() -> None:
    old, new = Runner(old_agent, set()), Runner(repaired_agent, set())

    unheard = silent_run(STREAM, old, new, Desk())

    assert verdict(unheard) == "go on"


# A small share


def test_a_customer_stays_with_one_version() -> None:
    assert chosen("Birch", "v2", 5) == chosen("Birch", "v2", 5)
    assert not chosen("Birch", "v2", 0)
    assert chosen("Birch", "v2", 100)


@pytest.mark.parametrize("number", range(100))
def test_a_larger_share_never_sends_a_customer_back(number: int) -> None:
    name = f"customer {number}"

    assert chosen(name, "v2", 5) <= chosen(name, "v2", 25)


@pytest.mark.parametrize("number", range(100))
def test_a_share_of_zero_percent_chooses_nobody(number: int) -> None:
    assert not chosen(f"customer {number}", "v2", 0)


def test_the_next_version_is_tried_by_other_customers() -> None:
    assert chosen("customer 57", "v2", 5)
    assert not chosen("customer 57", "v3", 5)


# The way back


@pytest.mark.parametrize("part", sorted(PARTS))
def test_each_changed_part_gives_a_new_name(part: str) -> None:
    assert version_name({**PARTS, part: "changed"}) != version_name(PARTS)


def test_the_order_of_the_parts_does_not_change_the_name() -> None:
    assert version_name(dict(reversed(PARTS.items()))) == version_name(PARTS)


def test_a_forgotten_part_is_an_error() -> None:
    with pytest.raises(ValueError, match="articles"):
        version_name({"prompt": "Answer in short sentences."})


def test_a_waiting_approval_ends_with_its_version() -> None:
    approvals = {"draft 1": "old", "draft 2": "new"}

    assert still_valid(approvals, running="old") == ["draft 1"]
