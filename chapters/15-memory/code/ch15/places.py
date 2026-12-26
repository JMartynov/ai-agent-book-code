"""Places where a sentence of a customer can end up."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Place:
    name: str
    copies: list[tuple[str, object]] = field(default_factory=list)
    locked: bool = False

    def store(self, customer: str, copy: object) -> None:
        self.copies.append((customer, copy))

    def erase(self, customer: str) -> None:
        if self.locked:
            raise OSError(f"{self.name} is locked")
        self.copies = [copy for copy in self.copies if copy[0] != customer]

    def holds(self, customer: str) -> bool:
        return any(owner == customer for owner, _ in self.copies)


def places() -> list[Place]:
    return [Place("table"), Place("search index"), Place("export file")]
