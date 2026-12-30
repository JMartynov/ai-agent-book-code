"""Shows each doubtful passage to a person, inside the whole draft."""

from __future__ import annotations

from collections.abc import Callable

from .rules import Finding, findings, sentences, three_answers


# region: marked
def marked(text: str) -> list[str]:
    lines = []
    for sentence in sentences(text):
        lines.append(sentence)
        for label, words, start in findings(sentence):
            lines.append(" " * start + "^" * len(words) + f" {label}?")
    return lines


# endregion: marked


# region: release
def release(text: str, person: Callable[[str, Finding], bool]) -> str:
    """The person gets the whole draft and one passage, for each passage again."""
    answer = three_answers(text)
    if answer != "ask":
        return answer
    for sentence in sentences(text):
        for found in findings(sentence):
            if not person(text, found):
                return "stopped by a person"
    return "pass"


# endregion: release
