"""Keeps each answer of a real run, and plays the run again without a model."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict

from ch21.play import Answer, Model, Request


# region: saved
def key(request: Request) -> str:
    text = json.dumps(asdict(request), sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()


class Recorder:
    """Asks the model only what it was never asked, and keeps each answer."""

    def __init__(self, model: Model) -> None:
        self.model = model
        self.saved: dict[str, Answer] = {}

    def answer(self, request: Request) -> Answer:
        if key(request) not in self.saved:
            self.saved[key(request)] = self.model.answer(request)
        return self.saved[key(request)]


class Replay:
    """Gives the saved answers, and never a guess."""

    def __init__(self, saved: dict[str, Answer]) -> None:
        self.saved = saved

    def answer(self, request: Request) -> Answer:
        if key(request) not in self.saved:
            raise NotSaved("the model was never asked this")
        return self.saved[key(request)]


# endregion: saved


class NotSaved(Exception):
    """The request is new, so only a real model can answer it."""
