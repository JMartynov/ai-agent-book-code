"""Second version: set a broken ticket aside, and keep the facts without a model."""

from __future__ import annotations

from collections import Counter, deque
from collections.abc import Callable, Iterable

from ch14.breaker import Breaker
from ch14.desk import Desk
from ch14.facts import BadTicket, Ticket, facts
from ch14.model import Model, ModelDown

ATTEMPTS = 3
Suggest = Callable[[Ticket, str], str]


class Queue:
    """In memory only. A real queue must survive a restart."""

    def __init__(self, ids: Iterable[str]) -> None:
        self.waiting = deque(ids)
        self.failed: Counter[str] = Counter()
        self.aside: list[str] = []


# region: note
def note(text: str, known: str, model: Model, breaker: Breaker, ai: bool) -> str:
    if not ai:
        return f"AI is off. {known}"
    if breaker.allows():
        try:
            answer = "".join(model.answer(text))
            breaker.success()
            return f"{answer} ({known})"
        except ModelDown:
            breaker.failure()
    return f"No model, a person decides. {known}"


# endregion: note


# region: work
def work(queue: Queue, desk: Desk, suggest: Suggest) -> None:
    while queue.waiting:
        id = queue.waiting[0]
        try:
            ticket = desk.read(id)
            known = facts(ticket)
        except BadTicket:
            queue.waiting.popleft()
            queue.failed[id] += 1
            if queue.failed[id] < ATTEMPTS:
                queue.waiting.append(id)  # the others go first
            else:
                queue.aside.append(id)
            continue
        desk.add_note(id, suggest(ticket, known))
        queue.waiting.popleft()


# endregion: work
