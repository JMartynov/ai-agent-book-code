"""What the example of chapter 29 promises."""

from __future__ import annotations

import pytest
from ch29.chance import stays_hidden
from ch29.replace import choose, count
from ch29.share import chosen, still_valid, verdict
from ch29.silent import Desk, Runner, silent_run
from ch29.stream import STREAM, TEST_SET, Answer, Ticket, new_agent, old_agent
from ch29.version import version_name

PARTS = {
    "code and packages": "3f2a",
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


def test_the_better_average_wins_the_first_way() -> None:
    assert choose(old_agent, new_agent, TEST_SET) is new_agent


def test_the_better_average_hides_false_promises() -> None:
    assert count(new_agent, STREAM, "right") > count(old_agent, STREAM, "right")
    assert count(new_agent, STREAM, "false promise") == 2


def test_no_customer_hears_the_silent_version() -> None:
    desk = Desk()
    old, new = Runner(old_agent, set()), Runner(new_agent, set())

    silent_run([Ticket(200, "refund")], old, new, desk)

    assert desk.sent == [Answer(200, "right")]


def test_the_silent_version_shows_its_false_promise_to_us() -> None:
    old, new = Runner(old_agent, set()), Runner(new_agent, set())

    unheard = silent_run([Ticket(200, "refund")], old, new, Desk())

    assert unheard == [Answer(200, "false promise")]


def test_with_a_shared_ledger_the_silent_version_sees_nothing() -> None:
    shared = set[int]()
    old, new = Runner(old_agent, shared), Runner(new_agent, shared)

    unheard = silent_run([Ticket(200, "refund")], old, new, Desk())

    assert unheard == []


def test_a_broken_silent_version_takes_no_answer_from_the_customer() -> None:
    desk = Desk()
    old, new = Runner(old_agent, set()), Runner(broken, set())

    unheard = silent_run([Ticket(1, "how to"), Ticket(2, "how to")], old, new, desk)

    assert desk.sent == [Answer(1, "right"), Answer(2, "right")]
    assert unheard == [Answer(1, "failed"), Answer(2, "failed")]


@pytest.mark.parametrize(
    "part", ["articles", "tools and their texts", "model settings"]
)
def test_each_changed_part_gives_a_new_name(part: str) -> None:
    assert version_name({**PARTS, part: "changed"}) != version_name(PARTS)


def test_a_forgotten_part_is_an_error() -> None:
    with pytest.raises(ValueError, match="articles"):
        version_name({"prompt": "Answer in short sentences."})


def test_a_customer_stays_with_one_version() -> None:
    assert chosen("Ana", "v2", 5) == chosen("Ana", "v2", 5)
    assert not chosen("Ana", "v2", 0)
    assert chosen("Ana", "v2", 100)


def test_who_was_chosen_stays_chosen_when_the_share_grows() -> None:
    assert chosen("customer 57", "v2", 5)
    assert chosen("customer 57", "v2", 25)


@pytest.mark.parametrize("number", range(100))
def test_a_larger_share_never_sends_a_customer_back(number: int) -> None:
    name = f"customer {number}"

    assert chosen(name, "v2", 5) <= chosen(name, "v2", 25)


def test_the_next_version_is_tried_by_other_customers() -> None:
    assert chosen("customer 57", "v2", 5)
    assert not chosen("customer 57", "v3", 5)


def test_one_false_promise_is_enough_to_go_back() -> None:
    assert verdict([Answer(1, "false promise")]) == "go back: false promise"


def test_an_unknown_kind_of_harm_stops_the_share() -> None:
    assert verdict([Answer(1, "rude")] * 200) == "go back: ['rude'] has no limit"


def test_a_few_tickets_mean_wait() -> None:
    assert verdict([Answer(1, "right")] * 149) == "wait"


def test_enough_right_answers_mean_go_on() -> None:
    assert verdict([Answer(1, "right")] * 150) == "go on"


def test_too_many_wrong_answers_mean_go_back() -> None:
    answers = [Answer(1, "right")] * 134 + [Answer(2, "wrong")] * 16

    assert verdict(answers) == "go back: wrong"


def test_more_failures_than_allowed_end_the_trial() -> None:
    answers = [Answer(1, "right")] * 197 + [Answer(1, "failed")] * 3

    assert verdict(answers) == "go back: failed"


def test_a_waiting_approval_ends_with_its_version() -> None:
    approvals = {"draft 1": "old", "draft 2": "new"}

    assert still_valid(approvals, running="old") == ["draft 1"]


def test_an_error_of_two_percent_often_hides_behind_twenty_tickets() -> None:
    assert stays_hidden(0.02, 20) == pytest.approx(0.67, abs=0.01)
