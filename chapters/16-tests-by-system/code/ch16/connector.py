"""A connector that repeats a note when the answer is lost."""

from __future__ import annotations


class Desk:
    def __init__(self, answers_to_lose: int = 0) -> None:
        self.notes: list[str] = []
        self.answers_to_lose = answers_to_lose

    def store(self, text: str) -> None:
        self.notes.append(text)
        if self.answers_to_lose > 0:
            self.answers_to_lose -= 1
            raise TimeoutError


def add_note(desk: Desk, text: str) -> str:
    try:
        desk.store(text)
    except TimeoutError:
        desk.store(text)
    return "done"
