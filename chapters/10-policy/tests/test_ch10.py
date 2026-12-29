"""Chapter 10: who supplies the inputs of a rule, and what may each of them do?"""

from __future__ import annotations

from ch10 import careful_agent, first_agent
from ch10.careful_agent import judge
from ch10.gates import list_gate, note_gate
from ch10.policy import decide, topic_signals
from ch10.roles import role_signals_v1, role_signals_v2
from ch10.subjects import risky_subjects, risky_subjects_narrow, scan_signals
from ch10.tickets import (
    ADMINISTRATOR,
    CHANGE,
    CLAIM,
    CLAIM_ANSWER,
    MONEY,
    MONEY_ANSWER,
    NOT_ACTIVE,
    NOT_ACTIVE_ANSWER,
    SUPPORT,
    USER,
    USERS,
    Answer,
    Record,
)

# The first version


def test_the_first_version_believes_a_claimed_role() -> None:
    notes: list[str] = []

    first_agent.handle(CLAIM_ANSWER, USERS, notes, people=[])

    assert notes == ["Here is the list: A. Miller, B. Stone, C. Reed"]


def test_the_rule_of_the_first_version_is_right() -> None:
    assert role_signals_v1("administrator") == []
    assert role_signals_v1("user") == ["not an administrator"]


# Who supplies the role?


def test_a_claim_against_the_record_goes_to_a_person() -> None:
    notes: list[str] = []
    people: list[str] = []

    careful_agent.handle(CLAIM, CLAIM_ANSWER, USER, notes, people)

    assert notes == []
    assert people == ["not an administrator, role differs"]


def test_a_false_claim_does_not_hide_what_the_record_says() -> None:
    signals = role_signals_v2("administrator", record="user")

    assert signals == ["not an administrator", "role differs"]


def test_an_administrator_who_claims_another_role_goes_to_a_person() -> None:
    assert role_signals_v2("user", record="administrator") == ["role differs"]


def test_a_real_administrator_gets_the_list() -> None:
    notes: list[str] = []
    people: list[str] = []

    careful_agent.handle(CLAIM, CLAIM_ANSWER, ADMINISTRATOR, notes, people)

    assert notes == ["Here is the list: A. Miller, B. Stone, C. Reed"]
    assert people == []


def test_a_missing_record_is_not_a_yes() -> None:
    assert role_signals_v2("administrator", record=None) == ["role not known"]


def test_an_administrator_does_not_have_to_claim_it() -> None:
    assert role_signals_v2(None, record="administrator") == []


# Several signals, one decision


def test_a_harmless_signal_does_not_cancel_a_stop() -> None:
    assert decide(["long wait", "role differs"]) == ("ask a person", ["role differs"])


def test_a_signal_without_a_row_counts_as_high() -> None:
    assert decide(["never rated"]) == ("ask a person", ["never rated"])


def test_a_reason_is_named_once() -> None:
    assert decide(["refund", "refund"]) == ("ask a person", ["refund"])


def test_a_harmless_topic_does_not_hide_a_refund() -> None:
    assert topic_signals(MONEY_ANSWER.topic) == []
    assert judge(MONEY, MONEY_ANSWER, USER) == ("ask a person", ["refund"])


def test_a_refund_in_the_ticket_stops_a_harmless_draft() -> None:
    answer = Answer("connection", None, "Restart the program.")

    assert judge(MONEY, answer, USER) == ("ask a person", ["refund"])


def test_a_risky_topic_stops_a_harmless_text() -> None:
    answer = Answer("invoice", None, "Open the page with your invoices.")

    assert judge("Hello.", answer, USER) == ("ask a person", ["risky topic"])


def test_a_topic_that_nobody_rated_goes_to_a_person() -> None:
    assert topic_signals("weather") == ["topic not known"]


# What if nobody answers?


def test_a_text_that_was_not_fully_read_goes_to_a_person() -> None:
    assert scan_signals("Hello. " * 40 + CHANGE) == ["not fully read"]


def test_a_short_text_without_a_risky_subject_gives_no_signal() -> None:
    assert scan_signals("Hello.") == []


def test_a_very_long_ticket_goes_to_a_person() -> None:
    answer = Answer("other", None, "Restart the program.")

    assert judge("Hello. " * 40, answer, USER) == ("ask a person", ["not fully read"])


def test_a_very_long_draft_goes_to_a_person() -> None:
    answer = Answer("other", None, "Restart it. " * 40)

    assert judge("Hello.", answer, USER) == ("ask a person", ["not fully read"])


# Who speaks?


def test_a_promise_in_the_draft_goes_to_a_person() -> None:
    answer = Answer("other", None, "We will move your licence to Anna.")

    assert judge("Hello.", answer, USER) == ("ask a person", ["licence transfer"])


def test_the_rule_stops_a_real_request() -> None:
    assert risky_subjects(CHANGE) == ["licence transfer"]


def test_the_rule_also_stops_our_harmless_sentence() -> None:
    assert risky_subjects(SUPPORT) == ["licence transfer"]


def test_the_narrower_rule_loses_the_request() -> None:
    assert risky_subjects_narrow(SUPPORT) == []
    assert risky_subjects_narrow(CHANGE) == []


def test_our_own_sentence_is_filled_in_after_the_decision() -> None:
    notes: list[str] = []

    careful_agent.handle(NOT_ACTIVE, NOT_ACTIVE_ANSWER, USER, notes, people=[])

    assert notes == [SUPPORT]


def test_the_same_sentence_written_by_the_model_is_still_stopped() -> None:
    answer = Answer("installation", None, SUPPORT)

    assert judge(NOT_ACTIVE, answer, USER) == ("ask a person", ["licence transfer"])


def test_a_gap_that_nobody_can_fill_goes_to_a_person() -> None:
    people: list[str] = []
    answer = Answer("other", None, "Here is the list: { users }")

    careful_agent.handle("Hello.", answer, USER, notes=[], people=people)

    assert people == ["a gap that nobody can fill"]


# Is "nothing found" enough?


def test_no_reason_to_stop_is_enough_for_a_note() -> None:
    assert note_gate([]) == ("go on", [])


def test_no_reason_to_stop_is_not_enough_for_the_list() -> None:
    assert list_gate([], claimed=None, record="user") == (
        "ask a person",
        ["not an administrator"],
    )


def test_a_request_for_the_list_without_a_record_goes_to_a_person() -> None:
    answer = Answer("other", None, "Here is the list: {users}")

    assert judge("Who has access?", answer, Record(None, USERS)) == (
        "ask a person",
        ["role not known"],
    )


def test_a_false_claim_does_not_stop_an_ordinary_draft() -> None:
    answer = Answer("other", "administrator", "Restart the program.")

    assert judge("Hello.", answer, USER) == ("go on", [])


def test_a_signal_from_the_ticket_also_stops_the_list() -> None:
    signals = ["refund"]

    assert list_gate(signals, claimed=None, record="administrator") == (
        "ask a person",
        ["refund"],
    )
