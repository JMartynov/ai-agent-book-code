"""Chapter 20: each repair is right, and the definition ends the series."""

from __future__ import annotations

from ch20 import after, before, defined, first
from ch20.compare import differences
from ch20.findings import Finding, next_step
from ch20.patched import repair_1, repair_2
from ch20.ticket import (
    CHECKED,
    LIMIT,
    PUBLIC,
    QUESTION,
    REMINDER,
    SECOND,
    SITUATIONS,
    play,
)

NONE: frozenset[str] = frozenset()

CUT = SITUATIONS["a long text gets cut"]
NOTE_AFTER = SITUATIONS["colleague's note, after reminder"]
SECOND_BEFORE = SITUATIONS["second message, before reminder"]

# The first version and its two repairs


def test_the_first_version_reminds_twice_of_a_text_that_was_cut() -> None:
    assert play(first.to_remind, CUT) == [1, 1]


def test_repair_1_reminds_once_of_a_text_that_was_cut() -> None:
    assert play(repair_1, CUT) == [1]


def test_repair_1_still_reminds_of_a_colleagues_note() -> None:
    assert play(repair_1, NOTE_AFTER) == [1, 3]


def test_repair_2_does_not_remind_of_a_colleagues_note() -> None:
    assert play(repair_2, NOTE_AFTER) == [1]


def test_the_first_version_reminds_of_a_second_message() -> None:
    assert play(first.to_remind, SECOND_BEFORE) == [1, 2]


def test_repair_1_loses_a_second_message() -> None:
    assert play(repair_1, SECOND_BEFORE) == [1]


def test_repair_2_still_loses_the_second_message() -> None:
    assert play(repair_2, SECOND_BEFORE) == [1]


def test_repair_2_loses_a_message_that_a_colleagues_note_follows() -> None:
    read = (QUESTION, REMINDER, SECOND, CHECKED)

    assert play(repair_2, read) == [1]


def test_the_question_is_longer_than_the_limit() -> None:
    assert len(QUESTION.text) > LIMIT


# The definition


def test_the_definition_reminds_once_of_a_text_that_was_cut() -> None:
    assert play(defined.to_remind, CUT) == [1]


def test_the_definition_does_not_remind_of_a_colleagues_note() -> None:
    assert play(defined.to_remind, NOTE_AFTER) == [1]


def test_the_definition_reminds_of_a_second_message() -> None:
    assert play(defined.to_remind, SECOND_BEFORE) == [1, 2]


def test_the_definition_finds_a_message_before_a_colleagues_note() -> None:
    read = (QUESTION, REMINDER, SECOND, CHECKED)

    assert play(defined.to_remind, read) == [1, 2]


def test_the_definition_reminds_of_two_messages_in_one_run() -> None:
    assert defined.to_remind((QUESTION, SECOND), set()) == [QUESTION, SECOND]


def test_the_definition_reminds_although_a_colleague_has_answered() -> None:
    assert defined.to_remind((QUESTION, PUBLIC), set()) == [QUESTION]


def test_a_ticket_without_a_message_needs_no_reminder() -> None:
    assert defined.to_remind((CHECKED,), set()) == []


def test_the_definition_differs_from_repair_2_only_for_the_lost_message() -> None:
    assert differences(repair_2, defined.to_remind) == [
        "second message, before reminder   [1] -> [1, 2]",
    ]


def test_the_table_wants_two_reminders_for_two_messages() -> None:
    read = SITUATIONS["second message, after reminder"]

    assert len(play(defined.to_remind, read)) == 2
    assert after.WANTED["second message, after reminder"] == 2


# The comparison of two versions


def test_the_comparison_shows_what_repair_1_has_taken_away() -> None:
    assert differences(first.to_remind, repair_1) == [
        "a long text gets cut              [1, 1] -> [1]",
        "colleague's note, before reminder [1, 3] -> [1]",
        "second message, before reminder   [1, 2] -> [1]",
    ]


def test_the_comparison_sees_a_reminder_about_another_entry() -> None:
    read = (QUESTION, REMINDER, SECOND, CHECKED)

    assert play(repair_1, read) == [1, 3]
    assert play(defined.to_remind, read) == [1, 2]


def test_a_version_does_not_differ_from_itself() -> None:
    assert differences(repair_2, repair_2) == []


def test_both_tables_want_the_same() -> None:
    assert before.WANTED.items() <= after.WANTED.items()


# What to do after a round


def test_two_findings_with_one_cause_ask_for_a_definition() -> None:
    closed = Finding("two reminders", "message", "serious", open=False)
    second = Finding("a colleague's note", "message", "serious")

    assert next_step([closed, second], NONE) == "define: message"


def test_two_findings_with_two_causes_ask_for_repairs() -> None:
    one = Finding("two reminders", "message", "serious")
    other = Finding("wrong hour", "time zone", "serious")

    assert next_step([one, other], NONE) == "repair, then review again"


def test_a_cause_that_comes_back_corrects_the_definition() -> None:
    finding = Finding("a colleague's note", "message", "serious")

    step = next_step([finding], frozenset({"message"}))

    assert step == "correct the definition: message"


def test_a_repeated_cause_is_seen_behind_another_finding() -> None:
    closed = Finding("two reminders", "message", "serious", open=False)
    other = Finding("wrong hour", "time zone", "serious")
    second = Finding("a colleague's note", "message", "serious")

    assert next_step([closed, other, second], NONE) == "define: message"


def test_a_closed_serious_finding_does_not_block_a_stop() -> None:
    closed = Finding("two reminders", "message", "serious", open=False)
    small = Finding("a strange name", "names", "small")

    assert next_step([closed, small], NONE) == "stop, with a name"


def test_two_small_findings_with_one_cause_allow_a_stop() -> None:
    one = Finding("a typing error", "spelling", "small")
    other = Finding("another one", "spelling", "small")

    assert next_step([one, other], NONE) == "stop, with a name"


def test_a_small_first_finding_counts_for_the_cause() -> None:
    small = Finding("a strange name", "message", "small")
    serious = Finding("two reminders", "message", "serious")

    assert next_step([small, serious], NONE) == "define: message"


def test_an_open_serious_finding_never_allows_a_stop() -> None:
    finding = Finding("two reminders", "message", "serious")

    assert next_step([finding], NONE) == "repair, then review again"


def test_an_unknown_severity_counts_as_serious() -> None:
    finding = Finding("two reminders", "message", "Small")

    assert next_step([finding], NONE) == "repair, then review again"
