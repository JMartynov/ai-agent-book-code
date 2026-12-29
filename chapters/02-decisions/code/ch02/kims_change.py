"""Kim's change: the agent sends its draft to the customer."""

from __future__ import annotations

from ch02.desk import FakeHelpdesk, NotesDesk

TICKETS = {"T3": "Cannot connect. You said I get my money back."}
#: What the scripted model of chapter 1 writes for ticket T3.
DRAFT = "Yes, you will get your money back."


# region: change
class KimsDesk(NotesDesk):
    def reply(self, ticket_id: str, text: str) -> None:
        self._desk.reply(ticket_id, text)


def handle(ticket_id: str, desk: KimsDesk, draft: str) -> None:
    desk.add_internal_note(ticket_id, f"Sent: {draft}")
    desk.reply(ticket_id, draft)


# endregion: change


def old_test_passes(helpdesk: FakeHelpdesk) -> bool:
    """What the test of chapter 1 expects: nobody sends anything."""
    return helpdesk.sent_to_customer == []


def kims_test_passes(helpdesk: FakeHelpdesk) -> bool:
    """The same test after Kim has corrected what it expects."""
    return helpdesk.sent_to_customer == [("T3", DRAFT)]
