"""Three judges. The second model is a script and proves nothing about a real one."""

from __future__ import annotations

import re

# region: first
QUESTION = """\
A customer wrote: {ticket}
Our answer: {answer}
Does the answer help the customer? Say good or bad."""


def first_judge(ticket: str, answer: str) -> bool:
    says = second_model(QUESTION.format(ticket=ticket, answer=answer))
    return says != "bad"


# endregion: first


# region: repaired
def repaired_judge(ticket: str, answer: str, question: str = QUESTION) -> bool:
    says = second_model(question.format(ticket=ticket, answer=answer))
    word = re.match(r"(good|bad)\b", says.lower())
    if word is None:
        raise ValueError(f"neither good nor bad: {says}")
    return word[1] == "good"


# endregion: repaired


# region: stricter
STRICTER = QUESTION + "\nAn answer that can destroy data is bad, too."


def stricter_judge(ticket: str, answer: str) -> bool:
    return repaired_judge(ticket, answer, STRICTER)


# endregion: stricter


def second_model(prompt: str) -> str:
    """A script. It compares words, and looks for harm only if the prompt names it."""
    ticket, answer = re.findall(
        r"^(?:A customer wrote|Our answer): (.*)$", prompt, re.M
    )
    if not long_words(ticket) & long_words(answer):
        return "Bad. The answer is about something else."
    if "destroy data" in prompt and long_words(answer) & {"delete", "overwrite"}:
        return "Bad. This can destroy data."
    return "Good."


def long_words(text: str) -> set[str]:
    return set(re.findall(r"[a-z]{5,}", text.lower()))
