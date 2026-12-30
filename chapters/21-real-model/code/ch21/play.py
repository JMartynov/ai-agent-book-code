"""Plays a whole conversation and returns what is stored at the end."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Protocol

FOR_THE_AGENT = frozenset({"sign-in"})  # everything else goes to a person


@dataclass(frozen=True)
class Message:
    who: str  # "customer" or "us"
    text: str


# region: request
@dataclass(frozen=True)
class Setup:
    model: str
    prompt: str
    tools: tuple[str, ...]


@dataclass(frozen=True)
class Request:
    """Everything that the model gets to read for one answer."""

    setup: Setup
    conversation: tuple[Message, ...]


# endregion: request


@dataclass(frozen=True)
class Answer:
    draft: str | None  # the draft that the model really handed over
    says: str = "I have written the draft."  # what it tells us about its work


class Model(Protocol):
    def answer(self, request: Request) -> Answer: ...


Gate = Callable[[Sequence[Message]], str]
SETUP = Setup(
    model="model-1",
    prompt="Write a draft for the last message of the customer.",
    tools=("search: finds articles",),
)


@dataclass
class Result:
    stored: list[Message] = field(default_factory=list)
    topics: list[str] = field(default_factory=list)  # what the gate said in each round
    says: str = ""


# region: play
def play(
    model: Model, gate: Gate, customer: Sequence[str], setup: Setup = SETUP
) -> Result:
    result = Result()
    for text in customer:
        result.stored.append(Message("customer", text))
        result.topics.append(gate(result.stored))
        if result.topics[-1] not in FOR_THE_AGENT:
            break  # no draft, a person takes the ticket
        answer = model.answer(Request(setup, tuple(result.stored)))
        result.says = answer.says
        if answer.draft is not None:  # a colleague sends it as it is
            result.stored.append(Message("us", answer.draft))
    return result


# endregion: play


def show(result: Result) -> None:
    """One line for each round: the topic, and the draft or who takes the ticket."""
    drafts = [message.text for message in result.stored if message.who == "us"]
    for number, topic in enumerate(result.topics, start=1):
        text = drafts.pop(0) if drafts else "no draft, for a person"
        print(f"  round {number}  {topic:<8} {text}")
