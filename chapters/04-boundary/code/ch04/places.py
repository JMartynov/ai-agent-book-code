"""Where a team finds the texts of the agent."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

#: Takes the number of a ticket and a text, and puts them where the team reads them.
Place = Callable[[str, str], None]


@dataclass
class TeamList:
    """A list on a page outside the helpdesk, for one team."""

    team: str
    lines: list[str] = field(default_factory=list)

    def add(self, ticket: str, text: str) -> None:
        self.lines.append(f"{ticket}: {text}")
