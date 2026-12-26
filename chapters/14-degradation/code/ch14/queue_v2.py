"""Second version: each loss takes one layer away, never the whole queue."""

from __future__ import annotations

from collections import Counter, deque
from collections.abc import Callable
from dataclasses import dataclass, field

from ch14.breaker import Breaker
from ch14.facts import BadTicket, Ticket, facts
from ch14.model import Model, ModelDown

ATTEMPTS = 3


@dataclass
class Result:
    notes: dict[str, str] = field(default_factory=dict)
    aside: list[str] = field(default_factory=list)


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
def work(
    tickets: list[Ticket], model: Model, breaker: Breaker, ai: Callable[[], bool]
) -> Result:
    result = Result()
    queue = deque(tickets)
    failed: Counter[str] = Counter()
    while queue:
        ticket = queue.popleft()
        try:
            known = facts(ticket)
        except BadTicket:
            failed[ticket.id] += 1
            if failed[ticket.id] < ATTEMPTS:
                queue.append(ticket)
            else:
                result.aside.append(ticket.id)
            continue
        result.notes[ticket.id] = note(ticket.text, known, model, breaker, ai())
    return result


# endregion: work
