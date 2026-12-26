"""A fake ticket. A script decides when somebody else writes."""

from __future__ import annotations

from dataclasses import dataclass, field

AGENT = "agent"
Moment = str  # "think" or "gap"


@dataclass(frozen=True)
class Message:
    author: str
    text: str
    answers: int | None = None  # the version that the agent had read
    second: int = 0


@dataclass
class Ticket:
    messages: list[Message]
    script: dict[Moment, Message] = field(default_factory=dict)
    log: list[str] = field(default_factory=list)

    @property
    def version(self) -> int:
        """Counts every change. A real helpdesk may count less."""
        return len(self.messages)

    def add(self, message: Message) -> None:
        self.messages.append(message)
        self.log.append(f"{message.author}: {message.text}")

    def meanwhile(self, moment: Moment) -> None:
        """Somebody else writes now, if the script says so. Once."""
        message = self.script.pop(moment, None)
        if message:
            self.add(message)


class TicketWithClock(Ticket):
    """The version is the time of the last change, in whole seconds."""

    @property
    def version(self) -> int:
        return self.messages[-1].second


def think(messages: list[Message]) -> str:
    """Stands in for the model: a fixed answer to the last message of a person."""
    last = [m for m in messages if m.author != AGENT][-1]
    if "solved" in last.text:
        return "Nothing to do, the problem is solved."
    return "Please send us the log file."
