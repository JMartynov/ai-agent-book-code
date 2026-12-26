"""Stands in for the model. After some calls it stops in the middle of an answer."""

from __future__ import annotations

from collections.abc import Iterator


class ModelDown(Exception):
    """A real client must turn its own errors, such as a timeout, into this one."""


class Model:
    def __init__(self, works: int) -> None:
        self.works = works
        self.calls = 0

    def answer(self, text: str) -> Iterator[str]:
        self.calls += 1
        yield "Suggestion: "
        if self.calls > self.works:
            raise ModelDown
        yield "ask for the version."
