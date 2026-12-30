"""Chapter 15: sentences with a source and an end. The memory is off by default.

Different from chapter 15: every sentence counts as not checked, and nothing is deleted.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Sentence:
    text: str
    source: str
    ends: date


@dataclass
class Memory:
    on: bool = False
    today: Callable[[], date] = date.today
    _sentences: dict[str, list[Sentence]] = field(default_factory=dict)

    def add(self, customer: str, sentence: Sentence) -> None:
        self._sentences.setdefault(customer, []).append(sentence)

    def about(self, customer: str) -> list[str]:
        if not self.on:
            return []
        return [
            f"not checked, from {sentence.source}: {sentence.text}"
            for sentence in self._sentences.get(customer, [])
            if self.today() < sentence.ends
        ]
