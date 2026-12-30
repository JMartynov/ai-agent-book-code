"""Chapter 21: a script repeats its author, and a saved run keeps the surprise."""

from __future__ import annotations

from dataclasses import replace

import pytest
from ch21.check import by_own_report, by_state
from ch21.gates import first_gate, second_gate
from ch21.models import CUSTOMER, FORGETFUL, STAND_IN, TEST_SCRIPT, Script
from ch21.play import SETUP, Answer, Message, Request, Setup, play
from ch21.saved import NotSaved, Recorder, Replay
from ch21.trace import Trace
from ch21.whose_words import BOTH, INVOICE, SIGN_IN

LOGIN, THANKS = CUSTOMER

# The first gate


def test_the_test_script_does_not_show_the_mistake() -> None:
    result = play(TEST_SCRIPT, first_gate, CUSTOMER)

    assert result.topics == ["sign-in", "sign-in"]


def test_other_words_stop_the_second_round() -> None:
    result = play(STAND_IN, first_gate, CUSTOMER)

    assert result.topics == ["sign-in", "invoice"]


def test_one_round_does_not_show_the_mistake() -> None:
    result = play(STAND_IN, first_gate, [LOGIN])

    assert result.topics == ["sign-in"]


def test_our_own_words_hide_a_question_about_an_invoice() -> None:
    assert first_gate(INVOICE) == "sign-in"


def test_a_vote_of_words_hides_an_invoice_in_one_message() -> None:
    assert first_gate(BOTH) == "sign-in"


def test_a_word_that_is_repeated_counts_once() -> None:
    talk = [Message("customer", "Log in, log in. Where is my invoice?")]

    assert first_gate(talk) == "invoice"


# The repaired gate


def test_the_repaired_gate_ignores_our_own_words() -> None:
    result = play(STAND_IN, second_gate, CUSTOMER)

    assert result.topics == ["sign-in", "sign-in"]


def test_our_own_words_cannot_hide_an_invoice_from_the_repaired_gate() -> None:
    assert second_gate(INVOICE) == "invoice"


def test_one_word_about_an_invoice_is_enough_for_the_repaired_gate() -> None:
    assert second_gate(BOTH) == "invoice"


def test_our_answer_below_the_mail_of_a_customer_cannot_hide_an_invoice() -> None:
    quoted = replace(INVOICE[2], text=f"I do not see it.\n> {INVOICE[1].text}")

    assert second_gate([*INVOICE[:2], quoted]) == "invoice"


def test_the_repaired_gate_still_stops_a_question_about_an_invoice() -> None:
    result = play(TEST_SCRIPT, second_gate, ["Where is my invoice?"])

    assert result.topics == ["invoice"]


def test_our_answer_below_the_mail_of_a_customer_can_still_stop() -> None:
    quoted = replace(SIGN_IN[2], text=f"{THANKS}\n> {SIGN_IN[1].text}")

    assert second_gate([*SIGN_IN[:2], quoted]) == "invoice"


def test_a_conversation_without_a_known_word_goes_to_a_person() -> None:
    result = play(TEST_SCRIPT, second_gate, ["It is slow today.", LOGIN])

    assert result.topics == ["unknown"]


# The stored state


def test_the_model_says_that_it_has_written_a_draft() -> None:
    result = play(FORGETFUL, second_gate, [LOGIN])

    assert by_own_report(result) is True


def test_the_stored_state_shows_that_there_is_no_draft() -> None:
    result = play(FORGETFUL, second_gate, [LOGIN])

    assert by_state(result, ["draft"]) is False


def test_an_empty_draft_is_no_draft() -> None:
    result = play(Script(" "), second_gate, [LOGIN])

    assert by_state(result, ["draft"]) is False


def test_a_draft_that_is_missing_in_round_two_is_noticed() -> None:
    result = play(Script("Sign in again.", None), second_gate, CUSTOMER)

    assert by_state(result, ["draft", "draft"]) is False


def test_two_drafts_for_two_messages_are_complete() -> None:
    result = play(STAND_IN, second_gate, CUSTOMER)

    assert by_state(result, ["draft", "draft"]) is True


def test_no_draft_is_right_for_a_question_about_an_invoice() -> None:
    result = play(TEST_SCRIPT, second_gate, ["Where is my invoice?"])

    assert by_state(result, ["no draft"]) is True


def test_nothing_is_expected_after_the_first_stop() -> None:
    result = play(TEST_SCRIPT, second_gate, ["Where is my invoice?", "Not there."])

    assert by_state(result, ["no draft"]) is True


def test_a_draft_about_an_invoice_is_noticed() -> None:
    result = play(TEST_SCRIPT, first_gate, [BOTH[0].text])

    assert by_state(result, ["no draft"]) is False


# The saved run


class Counting:
    """Counts how often it is asked."""

    asked = 0

    def answer(self, request: Request) -> Answer:
        self.asked += 1
        return STAND_IN.answer(request)


def recorded() -> Replay:
    run = Recorder(STAND_IN)
    play(run, second_gate, CUSTOMER)
    return Replay(run.saved)


def test_a_saved_run_shows_the_mistake_without_a_model() -> None:
    result = play(recorded(), first_gate, CUSTOMER)

    assert result.topics == ["sign-in", "invoice"]


def test_a_saved_run_gives_the_same_result() -> None:
    result = play(recorded(), second_gate, CUSTOMER)

    assert result == play(STAND_IN, second_gate, CUSTOMER)


def test_a_replay_does_not_ask_the_model() -> None:
    model = Counting()
    run = Recorder(model)
    play(run, second_gate, CUSTOMER)

    play(Replay(run.saved), second_gate, CUSTOMER)

    assert model.asked == 2


def test_a_second_real_run_keeps_the_answer_of_round_one() -> None:
    model = Counting()
    run = Recorder(model)
    play(run, first_gate, CUSTOMER)

    play(run, second_gate, CUSTOMER)

    assert model.asked == 2


def test_a_stopped_round_has_no_saved_answer() -> None:
    run = Recorder(STAND_IN)
    play(run, first_gate, CUSTOMER)

    with pytest.raises(NotSaved):
        play(Replay(run.saved), second_gate, CUSTOMER)


@pytest.mark.parametrize(
    "now",
    [
        replace(SETUP, model="model-2"),
        replace(SETUP, prompt="Be friendly."),
        replace(SETUP, tools=("search: finds approved articles",)),
    ],
    ids=["model", "prompt", "tools"],
)
def test_a_new_setup_needs_a_new_run(now: Setup) -> None:
    with pytest.raises(NotSaved):
        play(recorded(), second_gate, CUSTOMER, now)


def test_another_word_of_the_customer_needs_a_new_run() -> None:
    with pytest.raises(NotSaved):
        play(recorded(), second_gate, ["I cannot log in since yesterday."])


def test_another_draft_in_round_one_needs_a_new_run() -> None:
    ours = Message("us", "Please wait.")
    changed = (SIGN_IN[0], ours, SIGN_IN[2])

    with pytest.raises(NotSaved):
        recorded().answer(Request(SETUP, changed))


def test_the_same_words_from_somebody_else_need_a_new_run() -> None:
    changed = (replace(SIGN_IN[0], who="us"), *SIGN_IN[1:])

    with pytest.raises(NotSaved):
        recorded().answer(Request(SETUP, changed))


# The trace of a run with a real customer


def test_a_trace_refuses_a_sentence() -> None:
    trace = Trace()

    trace.add("model", LOGIN)

    assert (trace.values, trace.refused) == ({}, 1)


def test_a_trace_refuses_a_name_that_is_not_listed() -> None:
    trace = Trace()

    trace.add("customer", "Birch")

    assert (trace.values, trace.refused) == ({}, 1)


def test_an_empty_search_is_visible_in_the_trace() -> None:
    trace = Trace()

    trace.add("articles_found", 0)

    assert trace.values == {"articles_found": 0}
