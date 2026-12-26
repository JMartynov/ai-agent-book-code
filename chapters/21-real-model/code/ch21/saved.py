"""One saved conversation, and a replay that refuses when the setup has changed."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from dataclasses import asdict, dataclass

from .play import Answer, Gate, Result, play


def part(name: str, text: str) -> str:
    """A name and a hash, so that a changed text is a different part."""
    return f"{name}:{hashlib.sha256(text.encode()).hexdigest()[:12]}"


# region: setup
@dataclass(frozen=True)
class Setup:
    """What the model was asked with, apart from the conversation itself."""

    model: str
    prompt: str
    tools: tuple[str, ...]  # each one as a name and a hash of its text
    articles: tuple[str, ...]
    settings: tuple[str, ...] = ()

    def fingerprint(self) -> str:
        text = json.dumps(asdict(self), sort_keys=True)
        return hashlib.sha256(text.encode()).hexdigest()


# endregion: setup


class OldRun(Exception):
    """The saved run was made with a different setup."""


@dataclass(frozen=True)
class Saved:
    recorded_on: str
    fingerprint: str
    customer: Sequence[str]
    answers: Sequence[Answer]

    def answer(self, round_: int) -> Answer:
        if round_ > len(self.answers):
            raise OldRun(f"no saved answer for round {round_}")
        return self.answers[round_ - 1]


# region: replay
def replay(saved: Saved, now: Setup, gate: Gate) -> Result:
    if saved.fingerprint != now.fingerprint():
        raise OldRun(
            f"the run of {saved.recorded_on} had a different setup: record again"
        )
    return play(saved, gate, saved.customer)


# endregion: replay
