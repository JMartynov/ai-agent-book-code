"""Chapter 15: facts with an origin. The memory is off by default."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Memory:
    on: bool = False
    _facts: dict[str, list[tuple[str, str]]] = field(default_factory=dict)

    def add(self, org: str, fact: str, origin: str) -> None:
        self._facts.setdefault(org, []).append((fact, origin))

    def about(self, org: str) -> list[str]:
        if not self.on:
            return []
        return [f"{fact} (says: {who})" for fact, who in self._facts.get(org, [])]
