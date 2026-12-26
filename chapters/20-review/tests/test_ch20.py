"""Chapter 20: each repair is right, and the definition ends the series."""

from __future__ import annotations

from ch20 import defined, first, patched
from ch20.findings import Finding, next_step
from ch20.ticket import (
    CHECKED,
    HIDDEN_REPLY,
    INTERNAL_NOTE,
    LATE_REPLY,
    QUESTION,
    SHORTENED,
    STAFF_ANSWER,
    play,
)

NONE: frozenset[str] = frozenset()

# Three versions


def test_the_first_version_answers_a_shortened_message_twice() -> None:
    assert play(first.to_answer, SHORTENED) == [1, 1]


def test_the_repair_answers_a_shortened_message_once() -> None:
    assert play(patched.to_answer, SHORTENED) == [1]


def test_the_first_version_answers_a_late_reply() -> None:
    assert play(first.to_answer, LATE_REPLY) == [1, 2]


def test_the_repair_loses_a_late_reply() -> None:
    assert play(patched.to_answer, LATE_REPLY) == [1]


def test_the_definition_answers_a_shortened_message_once() -> None:
    assert play(defined.to_answer, SHORTENED) == [1]


def test_the_definition_answers_a_late_reply() -> None:
    assert play(defined.to_answer, LATE_REPLY) == [1, 2]


def test_the_first_version_answers_an_internal_note() -> None:
    assert play(first.to_answer, INTERNAL_NOTE) == [1, 3]


def test_the_repair_answers_an_internal_note() -> None:
    assert play(patched.to_answer, INTERNAL_NOTE) == [1, 3]


def test_the_definition_gives_an_internal_note_no_answer() -> None:
    assert play(defined.to_answer, INTERNAL_NOTE) == [1]


def test_a_ticket_without_a_message_needs_no_answer() -> None:
    assert defined.to_answer((CHECKED,), set()) is None


def test_an_internal_note_does_not_hide_a_reply() -> None:
    assert play(defined.to_answer, HIDDEN_REPLY) == [1, 2]


def test_the_agent_is_silent_after_a_public_answer_of_a_colleague() -> None:
    assert play(defined.to_answer, STAFF_ANSWER) == [1]


def test_an_internal_note_is_no_message() -> None:
    assert defined.is_message(QUESTION)
    assert not defined.is_message(CHECKED)


# What to do after a round


def test_two_findings_with_one_cause_ask_for_a_definition() -> None:
    findings = [Finding("1", "message", "major", open=False)]

    findings.append(Finding("2", "message", "major"))

    assert next_step(findings, NONE) == "define: message"


def test_two_findings_with_two_causes_ask_for_repairs() -> None:
    findings = [Finding("1", "message", "major"), Finding("2", "names", "major")]

    assert next_step(findings, NONE) == "repair, then review again"


def test_a_cause_with_a_definition_asks_for_repairs() -> None:
    findings = [Finding("1", "message", "major"), Finding("2", "message", "major")]

    step = next_step(findings, frozenset({"message"}))

    assert step == "repair, then review again"


def test_two_small_findings_with_one_cause_allow_a_stop() -> None:
    findings = [Finding("1", "typing", "minor"), Finding("2", "typing", "minor")]

    assert next_step(findings, NONE) == "stop, with a name"


def test_a_small_first_finding_counts_for_the_cause() -> None:
    findings = [Finding("1", "message", "minor"), Finding("2", "message", "major")]

    assert next_step(findings, NONE) == "define: message"


def test_an_open_major_finding_never_allows_a_stop() -> None:
    assert next_step([Finding("1", "names", "major")], NONE) != "stop, with a name"


def test_an_unknown_severity_never_allows_a_stop() -> None:
    assert next_step([Finding("1", "names", "Major")], NONE) != "stop, with a name"


def test_an_open_minor_finding_allows_a_stop() -> None:
    assert next_step([Finding("1", "names", "minor")], NONE) == "stop, with a name"
