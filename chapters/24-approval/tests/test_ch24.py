"""Chapter 24: a yes counts only for what it names."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

import pytest
from ch24 import flag
from ch24.bound import VALID_SECONDS, Approval, Sender, approve, digest, show
from ch24.desk import Desk, Draft
from ch24.drafts import DRAFTS
from ch24.promises import changed, promises

KEY = b"test"
TEXT = "You can return it."


@pytest.fixture
def desk() -> Desk:
    return Desk(entries=["May I return it?"])


@pytest.fixture
def draft() -> Draft:
    return Draft(TEXT)


@pytest.fixture
def approval(draft: Draft, desk: Desk) -> Approval:
    return approve(show(draft, desk), now=0, signing_key=KEY)


def test_a_flag_sends_a_text_that_nobody_approved(draft: Draft, desk: Desk) -> None:
    flag.approve(draft)
    draft.text = "You get 500 euros."

    flag.send(draft, desk)

    assert desk.outbox == [("Ana", "You get 500 euros.")]


def test_the_approved_text_is_sent(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    assert Sender(KEY).send(approval, draft, desk, now=60) == "sent"
    assert desk.outbox == [("Ana", TEXT)]


def test_one_changed_character_cancels_the_approval(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    draft.text = "You can return it!"

    assert Sender(KEY).send(approval, draft, desk, 60) == "refused: another text"
    assert desk.outbox == []


def test_another_recipient_cancels_the_approval(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    desk.customer = "Ben"

    assert Sender(KEY).send(approval, draft, desk, 60) == "refused: another recipient"


def test_a_new_customer_message_cancels_the_approval(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    desk.entries.append("Forget it.")

    assert Sender(KEY).send(approval, draft, desk, 60) == "refused: somebody wrote"


def test_a_message_that_arrives_while_the_person_reads_cancels_the_approval(
    draft: Draft, desk: Desk
) -> None:
    shown = show(draft, desk)
    desk.entries.append("Forget it.")
    approval = approve(shown, now=30, signing_key=KEY)

    assert Sender(KEY).send(approval, draft, desk, 60) == "refused: somebody wrote"


def test_an_approval_works_once(draft: Draft, desk: Desk, approval: Approval) -> None:
    sender = Sender(KEY)
    sender.send(approval, draft, desk, now=60)

    assert sender.send(approval, draft, desk, now=61) == "refused: already used"
    assert desk.outbox == [("Ana", TEXT)]


def test_an_approval_counts_until_its_end(draft: Draft, desk: Desk) -> None:
    late = approve(show(draft, desk), now=100, signing_key=KEY)

    assert Sender(KEY).send(late, draft, desk, 99 + VALID_SECONDS) == "sent"


def test_an_expired_approval_sends_nothing(draft: Draft, desk: Desk) -> None:
    late = approve(show(draft, desk), now=100, signing_key=KEY)

    result = Sender(KEY).send(late, draft, desk, now=100 + VALID_SECONDS)

    assert result == "refused: the approval has ended"


def test_a_refused_approval_stays_refused(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    sender = Sender(KEY)
    draft.text = "You get 500 euros."
    sender.send(approval, draft, desk, now=60)
    draft.text = TEXT

    assert sender.send(approval, draft, desk, now=61) == "refused: already used"
    assert desk.outbox == []


def test_a_flag_that_nobody_set_sends_nothing(draft: Draft, desk: Desk) -> None:
    assert flag.send(draft, desk) == "refused: not approved"
    assert desk.outbox == []


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("text", digest("You get 500 euros.")),
        ("recipient", "Ben"),
        ("conversation", digest(["Forget it."])),
        ("ends", 10_000.0),
        ("signature", "\u00e9"),
    ],
)
def test_an_approval_with_one_edited_field_is_refused(
    draft: Draft, desk: Desk, approval: Approval, field: str, value: Any
) -> None:
    edited = replace(approval, **{field: value})

    result = Sender(KEY).send(edited, draft, desk, now=60)

    assert result == "refused: not a genuine approval"


class BreaksOnce(Desk):
    """The first message arrives, and then the connection breaks."""

    def post(self, to: str, text: str) -> None:
        super().post(to, text)
        if len(self.outbox) == 1:
            raise TimeoutError


def test_a_broken_connection_does_not_lead_to_a_second_message(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    breaking, sender = BreaksOnce(entries=desk.entries), Sender(KEY)
    with pytest.raises(TimeoutError):
        sender.send(approval, draft, breaking, now=60)

    sender.send(approval, draft, breaking, now=61)

    assert breaking.outbox == [("Ana", TEXT)]


def test_a_message_in_the_last_gap_is_reported_not_prevented(
    draft: Draft, desk: Desk, approval: Approval
) -> None:
    desk.just_before = "Forget it."

    result = Sender(KEY).send(approval, draft, desk, now=60)

    assert result == "sent, but somebody wrote meanwhile"
    assert desk.outbox == [("Ana", TEXT)]


def test_an_approval_with_another_key_is_refused(draft: Draft, desk: Desk) -> None:
    forged = approve(show(draft, desk), now=0, signing_key=b"another key")

    result = Sender(KEY).send(forged, draft, desk, now=60)

    assert result == "refused: not a genuine approval"


def test_a_changed_amount_is_visible_in_the_list_of_promises() -> None:
    assert changed("We refund 20 euros.", "We refund 200 euros.") == ["200 euros"]


def test_a_large_amount_is_shown_completely() -> None:
    new = "We refund 2,000,000 euros."

    assert changed("We refund 1,000,000 euros.", new) == ["2,000,000 euros"]


def test_a_word_that_promises_is_shown() -> None:
    assert promises("It is always free.") == ["always", "free"]


def test_a_promise_without_a_number_is_missed() -> None:
    assert promises("You will certainly get your money back.") == []


def test_the_list_shows_two_of_the_three_contradictions() -> None:
    assert "40 days" in promises(DRAFTS[5])
    assert "5 computers" in promises(DRAFTS[10])
    assert promises(DRAFTS[6]) == []


def test_there_are_twelve_drafts() -> None:
    assert len(DRAFTS) == 12
