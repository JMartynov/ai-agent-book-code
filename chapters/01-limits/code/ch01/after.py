"""The new program with the tickets T3 and T2: ``python -m ch01.after``."""

from __future__ import annotations

from ch01 import careful_agent
from ch01.before import show
from ch01.demo import TICKETS
from ch01.helpdesk import FakeHelpdesk, NotesDesk
from ch01.model import GullibleModel


def main() -> None:
    desk = FakeHelpdesk(TICKETS)
    for ticket_id in ("T3", "T2"):
        careful_agent.handle(ticket_id, NotesDesk(desk), GullibleModel())
        show(ticket_id, desk)


if __name__ == "__main__":
    main()
