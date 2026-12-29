"""Chapter 12: after a write without an answer, the only honest state is "unknown"."""

from __future__ import annotations

import pytest
from ch12.careful import settle, write_once
from ch12.clock import Clock
from ch12.helpdesk import ONE_HOUR, Crash, Fault, Helpdesk, Note
from ch12.ledger import Entry, Ledger, State
from ch12.look_then_send import write_and_look
from ch12.naive import write_with_retry
from ch12.trail import Trail, append, first_break

STEP, TEXT = "ticket-7/note", "Licence renewed until May."

# The first version


def test_a_retry_after_a_lost_answer_writes_two_notes() -> None:
    desk = Helpdesk(Clock(), Fault.ANSWER_LOST)

    assert write_with_retry(TEXT, desk) == "done"
    assert len(desk.notes()) == 2


def test_a_retry_repairs_a_lost_note() -> None:
    desk = Helpdesk(Clock(), Fault.NOTE_LOST)

    assert write_with_retry(TEXT, desk) == "done"
    assert len(desk.notes()) == 1


# The second version


def test_a_search_repairs_a_lost_answer() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.ANSWER_LOST)

    assert write_and_look(TEXT, desk, clock) == "done"
    assert (desk.posts, len(desk.notes())) == (1, 1)


def test_sending_again_after_a_search_can_double_a_late_note() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.STORED_LATE)

    assert write_and_look(TEXT, desk, clock) == "done"
    assert clock.now == 180
    clock.wait(ONE_HOUR)
    assert len(desk.notes()) == 2


def test_the_second_version_takes_a_broken_search_for_nothing_found() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.SEARCH_FAILS)

    assert write_and_look(TEXT, desk, clock) == "done"
    assert len(desk.notes()) == 2


# One post


def test_a_lost_answer_leads_to_one_note() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.ANSWER_LOST)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.DONE
    assert (desk.posts, len(desk.notes())) == (1, 1)


def test_a_finished_step_is_not_sent_again() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock)

    write_once(STEP, TEXT, desk, ledger, clock)
    write_once(STEP, TEXT, desk, ledger, clock)

    assert desk.posts == 1


def test_the_step_is_recorded_before_the_post() -> None:
    clock, ledger = Clock(), Ledger()
    seen: list[State] = []

    class Watching(Helpdesk):
        def add_note(self, text: str, mark: str) -> None:
            seen.append(ledger[STEP].state)

    write_once(STEP, TEXT, Watching(clock), ledger, clock)

    assert seen == [State.PENDING]


def test_a_refused_write_may_be_sent_again() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock, Fault.REFUSED)

    assert write_once(STEP, TEXT, desk, ledger, clock) == State.FAILED
    assert write_once(STEP, TEXT, desk, ledger, clock) == State.DONE
    assert len(desk.notes()) == 1


def test_an_unexpected_error_counts_as_unknown() -> None:
    clock = Clock()

    class Broken(Helpdesk):
        def add_note(self, text: str, mark: str) -> None:
            super().add_note(text, mark)
            raise ValueError("the answer is not readable")

    desk = Broken(clock)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.DONE
    assert desk.posts == 1


# Nothing found


def test_nothing_found_is_not_reported_as_failed() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.NOTE_LOST)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.ASK_A_PERSON


def test_a_helpdesk_that_surely_stopped_allows_a_second_post() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock, Fault.NOTE_LOST, stops_at_timeout=True)

    assert write_once(STEP, TEXT, desk, ledger, clock) == State.FAILED
    assert write_once(STEP, TEXT, desk, ledger, clock) == State.DONE
    assert len(desk.notes()) == 1


def test_without_a_mark_a_lost_answer_looks_like_a_lost_note() -> None:
    clock = Clock()
    ledger = Ledger({STEP: Entry("a mark that no note has", State.PENDING)})
    desk = Helpdesk(clock, stops_at_timeout=True)
    desk.add_note(TEXT, mark="")

    assert write_once(STEP, TEXT, desk, ledger, clock) == State.FAILED
    assert write_once(STEP, TEXT, desk, ledger, clock) == State.DONE
    assert len(desk.notes()) == 2


def test_a_failed_search_asks_a_person() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.SEARCH_FAILS, stops_at_timeout=True)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.ASK_A_PERSON


def test_only_a_successful_last_search_is_a_proof() -> None:
    answers = iter([False, False, False])

    class DiesLater(Helpdesk):
        def find_note(self, mark: str) -> bool:
            return next(answers)  # then it raises StopIteration

    clock = Clock()
    desk = DiesLater(clock, Fault.NOTE_LOST, stops_at_timeout=True)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.ASK_A_PERSON


def test_a_timeout_of_the_search_proves_nothing() -> None:
    class SlowSearch(Helpdesk):
        def find_note(self, mark: str) -> bool:
            raise TimeoutError

    clock = Clock()
    desk = SlowSearch(clock, Fault.NOTE_LOST, stops_at_timeout=True)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.ASK_A_PERSON


def test_a_step_that_waits_for_a_person_is_left_alone() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock, Fault.NOTE_LOST)
    write_once(STEP, TEXT, desk, ledger, clock)

    assert write_once(STEP, TEXT, desk, ledger, clock) == State.ASK_A_PERSON
    assert desk.posts == 1


def test_a_note_after_the_window_finds_a_person_already_asked() -> None:
    clock = Clock()
    desk = Helpdesk(clock, Fault.STORED_LATE)

    assert write_once(STEP, TEXT, desk, Ledger(), clock) == State.ASK_A_PERSON
    clock.wait(ONE_HOUR)
    assert len(desk.notes()) == 1


def test_a_late_note_inside_the_window_settles_the_step() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock)
    entry = ledger.start(STEP)
    desk._stored.append(Note(TEXT, entry.mark, visible_from=30))

    assert settle(entry, desk, clock) == State.DONE
    assert clock.now == 60


# A crash


def test_a_restart_after_a_crash_searches_before_it_sends() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock, Fault.CRASH)
    with pytest.raises(Crash):
        write_once(STEP, TEXT, desk, ledger, clock)
    assert ledger[STEP].state == State.PENDING

    assert write_once(STEP, TEXT, desk, ledger, clock) == State.DONE
    assert desk.posts == 1


def test_a_crash_during_the_search_leads_to_another_search() -> None:
    clock, ledger = Clock(), Ledger()
    desk = Helpdesk(clock)
    entry = ledger.start(STEP)
    desk.add_note(TEXT, entry.mark)
    entry.state = State.UNKNOWN

    assert write_once(STEP, TEXT, desk, ledger, clock) == State.DONE
    assert desk.posts == 1


# The mark


def test_two_steps_have_different_marks() -> None:
    ledger = Ledger()

    assert ledger.start("ticket-7/note").mark != ledger.start("ticket-8/note").mark


def test_a_second_attempt_keeps_the_mark() -> None:
    ledger = Ledger()

    assert ledger.start(STEP).mark == ledger.start(STEP).mark


# The trail


def a_trail() -> Trail:
    trail: Trail = []
    append(trail, "step 1 done")
    append(trail, "step 2 ask a person")
    append(trail, "step 3 done")
    return trail


def test_a_changed_entry_breaks_the_trail() -> None:
    trail = a_trail()

    trail[1] = ("step 2 done", trail[1][1])

    assert first_break(trail) == 1


def test_a_missing_last_entry_needs_a_value_from_outside() -> None:
    trail = a_trail()
    kept_elsewhere = trail[-1][1]

    trail.pop()

    assert first_break(trail) is None
    assert trail[-1][1] != kept_elsewhere
