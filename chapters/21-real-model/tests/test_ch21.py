"""What the example of chapter 21 promises."""

from __future__ import annotations

from dataclasses import replace

import pytest
from ch21 import gates
from ch21.check import by_own_report, by_state
from ch21.models import Different, Forgetful, Short
from ch21.play import Answer, Message, play
from ch21.saved import OldRun, Saved, Setup, part, replay
from ch21.trace import Trace

LOGIN = "I cannot log in since this morning."
THANKS = "Thank you, that worked! Where do I find the release notes?"
TOOL = part("read_ticket", "Reads one ticket.")
ARTICLE = part("article-7", "Reset the password.")
SETUP = Setup("model-1", "Answer briefly.", (TOOL,), (ARTICLE,))
SAVED = Saved(
    "2026-12-23",
    SETUP.fingerprint(),
    (LOGIN, THANKS),
    (Different().answer(1), Different().answer(2)),
)


def test_one_round_does_not_show_the_defect() -> None:
    result = play(Different(), gates.first, [LOGIN])

    assert result.stopped_in is None


def test_the_short_script_does_not_show_the_defect() -> None:
    result = play(Short(), gates.first, [LOGIN, THANKS])

    assert result.stopped_in is None


def test_our_own_reply_stops_the_second_round() -> None:
    result = play(Different(), gates.first, [LOGIN, THANKS])

    assert result.stopped_in == 2


def test_our_own_reply_lowers_the_risk_of_the_first_gate() -> None:
    conversation = [
        Message("customer", "Where is my invoice?"),
        Message("agent", "Please log in. You find it behind the login page."),
        Message("customer", "I do not see it."),
    ]

    assert gates.first(conversation) == "LOW"


def test_our_own_reply_cannot_lower_the_risk_of_the_second_gate() -> None:
    conversation = [
        Message("customer", "Where is my invoice?"),
        Message("agent", "Please log in. You find it behind the login page."),
        Message("customer", "I do not see it."),
    ]

    assert gates.second(conversation) == "MEDIUM"


def test_the_second_gate_ignores_our_own_words() -> None:
    result = play(Different(), gates.second, [LOGIN, THANKS])

    assert result.stopped_in is None


def test_a_risky_word_of_the_customer_still_stops() -> None:
    result = play(Short(), gates.second, ["Where is my invoice?"])

    assert result.stopped_in == 1


def test_a_saved_run_shows_the_defect_without_a_model() -> None:
    result = replay(SAVED, SETUP, gates.first)

    assert result.stopped_in == 2


@pytest.mark.parametrize(
    "now",
    [
        replace(SETUP, model="model-2"),
        replace(SETUP, prompt="Answer in detail."),
        replace(SETUP, tools=(TOOL, part("search", "Searches."))),
        replace(SETUP, articles=(part("article-7", "New text."),)),
        replace(SETUP, settings=("effort: high",)),
    ],
    ids=["model", "prompt", "tools", "articles", "settings"],
)
def test_a_run_with_a_different_setup_is_not_replayed(now: Setup) -> None:
    with pytest.raises(OldRun):
        replay(SAVED, now, gates.second)


class Counting:
    """Counts how often it is asked."""

    asked = 0

    def answer(self, round_: int) -> Answer:
        self.asked += 1
        return Answer("Please log in.", "Done.")


def test_a_stopped_round_does_not_ask_the_model() -> None:
    model = Counting()

    play(model, gates.second, ["Where is my invoice?"])

    assert model.asked == 0


def test_a_missing_answer_is_not_invented() -> None:
    saved = replace(SAVED, answers=(Answer("Please log in again.", "Done."),))

    with pytest.raises(OldRun):
        replay(saved, SETUP, gates.second)


def test_the_report_of_the_model_hides_a_missing_reply() -> None:
    result = play(Forgetful(), gates.second, [LOGIN])

    assert by_own_report(result) is True


def test_the_stored_state_shows_a_missing_reply() -> None:
    result = play(Forgetful(), gates.second, [LOGIN])

    assert by_state(result) is False


def test_a_reply_that_is_missing_in_round_two_is_noticed() -> None:
    forgets = replace(SAVED, answers=(Answer("Log in again.", ""), Answer(None, "")))

    result = play(forgets, gates.second, [LOGIN, THANKS])

    assert by_state(result) is False


def test_an_empty_reply_is_not_a_reply() -> None:
    empty = replace(SAVED, answers=(Answer(" ", "I have written the reply."),))

    assert by_state(play(empty, gates.second, [LOGIN])) is False


def test_a_new_text_under_the_same_name_is_a_different_part() -> None:
    assert part("article-7", "old text") != part("article-7", "new text")


def test_a_trace_refuses_the_text_of_a_customer() -> None:
    trace = Trace()

    trace.add("model", LOGIN)

    assert (trace.values, trace.refused) == ({}, 1)


def test_a_trace_refuses_a_name_that_is_not_listed() -> None:
    trace = Trace()

    trace.add("customer", "Mara")

    assert (trace.values, trace.refused) == ({}, 1)


def test_an_empty_search_is_visible_in_the_trace() -> None:
    trace = Trace()

    trace.add("articles_found", 0)

    assert trace.values == {"articles_found": 0}
