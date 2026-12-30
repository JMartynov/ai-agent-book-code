"""A made-up helpdesk with one conversation. A message that is out cannot come back."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Draft:
    """A stored reply. Anybody who can write to the store can change it."""

    text: str
    approved: bool = False


@dataclass
class Desk:
    customer: str = "Ana"
    entries: list[str] = field(default_factory=list)  # messages and notes, not our own
    outbox: list[tuple[str, str]] = field(default_factory=list)
    just_before: str | None = None  # a message that arrives in the last moment

    def post(self, to: str, text: str) -> None:
        if self.just_before is not None:
            self.entries.append(self.just_before)
            self.just_before = None
        self.outbox.append((to, text))
