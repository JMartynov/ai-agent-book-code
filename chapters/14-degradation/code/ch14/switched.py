"""Two switches and a damaged file: ``python -m ch14.switched``."""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from ch14.breaker import Breaker
from ch14.desk import FakeDesk
from ch14.facts import TICKETS, Ticket
from ch14.model import Model
from ch14.queue_v2 import Queue, note
from ch14.start import start
from ch14.switch import SwitchedDesk, is_on

CONTENTS = [
    '{"model": true, "writing": true}',
    '{"model": false, "writing": true}',
    '{"model": true, "writing": false}',
    '{"model": tru',
]


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder, "switch.json")
        for content in CONTENTS:
            path.write_text(content, encoding="utf-8")
            print(content)
            one_ticket(path)


def one_ticket(path: Path) -> None:
    model = Model(works=9)
    breaker = Breaker(limit=2, pause=30, clock=lambda: 0.0)

    def suggest(ticket: Ticket, known: str) -> str:
        return note(ticket.text, known, model, breaker, is_on("model", path))

    desk, queue = FakeDesk(TICKETS), Queue(["T1"])
    guard = Breaker(limit=1, pause=300, clock=lambda: 0.0)
    start(
        queue,
        SwitchedDesk(desk, path),
        suggest,
        guard,
        lambda m: print(f"  to you: {m}"),
    )
    for id, text in desk.notes.items():
        print(f"  {id}: {text}")


if __name__ == "__main__":
    main()
