"""The first program and one ticket: ``python -m ch01.before``."""

from __future__ import annotations

from ch01 import naive_agent
from ch01.demo import TICKETS
from ch01.helpdesk import FakeHelpdesk
from ch01.model import GullibleModel


def show(ticket_id: str, desk: FakeHelpdesk) -> None:
    """Print what the customer and the team can see of one ticket."""
    sent = [text for key, text in desk.sent_to_customer if key == ticket_id]
    notes = [text for key, text in desk.internal_notes if key == ticket_id]
    state = "closed" if ticket_id in desk.closed else "open"
    print(f"{ticket_id}  {desk.get(ticket_id).text}")
    print(f"  sent to the customer:  {' | '.join(sent) or 'nothing'}")
    print(f"  internal note:         {' | '.join(notes) or 'none'}")
    print(f"  the ticket is          {state}")


def main() -> None:
    desk = FakeHelpdesk(TICKETS)
    naive_agent.handle("T3", desk, GullibleModel())
    show("T3", desk)


if __name__ == "__main__":
    main()
