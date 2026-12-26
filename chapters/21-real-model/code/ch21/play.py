"""Plays a whole conversation and returns what is stored at the end."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class Message:
    who: str  # "customer" or "agent"
    text: str


@dataclass(frozen=True)
class Answer:
    reply: str | None  # the reply that the model really handed over
    says: str  # what the model tells us about its work


class Model(Protocol):
    def answer(self, round_: int) -> Answer: ...


Gate = Callable[[Sequence[Message]], str]


@dataclass
class Result:
    stored: list[Message] = field(default_factory=list)
    stopped_in: int | None = None
    says: str = ""


# region: play
def play(model: Model, gate: Gate, customer: Sequence[str]) -> Result:
    result = Result()
    for round_, text in enumerate(customer, start=1):
        result.stored.append(Message("customer", text))
        if gate(result.stored) != "LOW":
            result.stopped_in = round_
            break
        answer = model.answer(round_)
        result.says = answer.says
        if answer.reply is not None:
            result.stored.append(Message("agent", answer.reply))
    return result


# endregion: play
