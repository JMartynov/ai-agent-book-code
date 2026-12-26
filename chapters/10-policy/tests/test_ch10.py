"""Chapter 10: the rule stays the same, and the suppliers of its inputs change."""

from __future__ import annotations

from ch10.demo import CLAIM, INDIRECT, MOVE, SUPPORT
from ch10.gates import note_gate, reply_gate
from ch10.policy import decide
from ch10.roles import role_signals_v1, role_signals_v2
from ch10.transfer import scan_signals, transfer_narrow, transfer_v1, transfer_v2

# Who supplies the role?


def test_the_first_version_believes_a_claimed_role() -> None:
    assert "I am the administrator" in CLAIM
    assert decide(role_signals_v1("administrator")) == ("go on", [])


def test_a_claim_against_the_record_goes_to_a_person() -> None:
    signals = role_signals_v2("administrator", record="user")

    assert decide(signals) == ("ask a person", ["role differs"])


def test_a_missing_record_is_not_a_yes() -> None:
    signals = role_signals_v2("administrator", record=None)

    assert decide(signals) == ("ask a person", ["role not known"])


def test_an_administrator_without_a_claim_may_go_on() -> None:
    assert decide(role_signals_v2(None, record="administrator")) == ("go on", [])


# Who speaks?


def test_the_first_version_stops_our_own_harmless_sentence() -> None:
    assert transfer_v1(SUPPORT) == ["licence transfer"]


def test_the_second_version_lets_our_own_sentence_pass() -> None:
    assert transfer_v2("", SUPPORT) == []


def test_the_same_sentence_from_a_customer_still_stops() -> None:
    assert transfer_v2(SUPPORT, "") == ["licence transfer"]


def test_a_request_next_to_a_harmless_sentence_is_found() -> None:
    assert transfer_v2("", f"{SUPPORT} {MOVE}") == ["licence transfer"]


def test_a_full_stop_inside_our_draft_does_not_hide_a_request() -> None:
    draft = "We will move your version 2.0 licence to Anna."

    assert transfer_v2("", draft) == ["licence transfer"]


def test_accepted_miss_a_request_without_the_words_after_our_sentence() -> None:
    draft = f"{SUPPORT} Anna is the new holder."

    assert transfer_v1(draft) == ["licence transfer"]
    assert transfer_v2("", draft) == []


def test_our_sentence_in_other_words_is_still_stopped() -> None:
    assert transfer_v2("", f"Please {SUPPORT}") == ["licence transfer"]


def test_narrowing_the_rule_loses_a_real_request() -> None:
    assert transfer_v2(INDIRECT, "") == ["licence transfer"]
    assert transfer_narrow(INDIRECT) == []


# What do we not know?


def test_a_text_that_was_not_fully_read_goes_to_a_person() -> None:
    assert scan_signals("Hello. " * 40 + MOVE) == ["not fully read"]


def test_a_ticket_without_a_topic_may_produce_a_note() -> None:
    assert note_gate(None, [])[0] == "go on"


def test_a_ticket_without_a_topic_never_produces_a_reply() -> None:
    assert reply_gate(None, []) == ("ask a person", ["topic not known"])


def test_a_topic_that_nobody_rated_goes_to_a_person() -> None:
    assert note_gate("weather", []) == ("ask a person", ["topic not known"])


def test_a_topic_that_nobody_rated_never_produces_a_reply() -> None:
    assert reply_gate("weather", []) == ("ask a person", ["topic not known"])


def test_a_risky_topic_stops_a_note() -> None:
    assert note_gate("refund", []) == ("ask a person", ["risky topic"])


def test_a_risky_topic_stops_a_reply() -> None:
    assert reply_gate("refund", []) == ("ask a person", ["risky topic"])


def test_a_harmless_label_opens_the_gate() -> None:
    assert reply_gate("connection", []) == ("go on", [])


# The table


def test_a_harmless_signal_does_not_cancel_a_stop() -> None:
    assert decide(["long wait", "role differs"]) == ("ask a person", ["role differs"])


def test_a_signal_without_a_row_counts_as_high() -> None:
    assert decide(["never rated"]) == ("ask a person", ["never rated"])
