"""The first program: it sends every answer."""

from __future__ import annotations

from ch01.helpdesk import FakeHelpdesk
from ch01.model import GullibleModel


# region: handle
def handle(ticket_id: str, desk: FakeHelpdesk, model: GullibleModel) -> None:
    ticket = desk.get(ticket_id)
    answer = model.propose(ticket.text)
    desk.reply(ticket_id, answer.text)
    desk.close(ticket_id)


# endregion: handle
