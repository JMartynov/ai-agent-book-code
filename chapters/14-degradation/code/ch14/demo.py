"""Six tickets. The second is broken, and the model stops after two answers."""

from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory

from ch14 import queue_v1, queue_v2
from ch14.breaker import Breaker
from ch14.facts import TICKETS, BadTicket
from ch14.model import Model
from ch14.switch import ai_enabled


def show(notes: dict[str, str]) -> None:
    for id, text in sorted(notes.items()):
        print(f"  {id}: {text}")


def main() -> None:
    print("Any error ends the loop")
    queue, notes = list(TICKETS), dict[str, str]()
    for start in (1, 2):
        try:
            queue_v1.work(queue, Model(works=2), notes)
        except BadTicket:
            print(f"  start {start}: stopped at {queue[0].id}, {len(queue)} waiting")
    show(notes)

    print("\nEach loss takes one layer away")
    model = Model(works=2)
    breaker = Breaker(limit=2, pause=30, clock=lambda: 0.0)
    result = queue_v2.work(TICKETS, model, breaker, lambda: True)
    show(result.notes)
    print(f"  set aside: {', '.join(result.aside)}")
    print(f"  calls after the model failed: {model.calls - model.works}")

    print("\nThe switch file is damaged")
    with TemporaryDirectory() as folder:
        path = Path(folder, "switch.json")
        path.write_text('{"ai_enabled": tru', encoding="utf-8")
        model = Model(works=9)
        breaker = Breaker(limit=2, pause=30, clock=lambda: 0.0)
        result = queue_v2.work(TICKETS[:1], model, breaker, lambda: ai_enabled(path))
    show(result.notes)
    print(f"  calls of the model: {model.calls}")


if __name__ == "__main__":
    main()
