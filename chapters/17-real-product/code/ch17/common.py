"""The same questions to the emulator and to the product."""

from __future__ import annotations

from collections.abc import Callable

from ch17.desks import Desk

QUESTIONS = {
    "plain text": "Thank you. All good.",
    "letters with marks": "Grüße aus Köln",
    "an emoji": "Great 🙂 Now open the page Users.",
    "spaces at the end": "All good.  ",
    "a long text": "x" * 300,
}


# region: common
def answers(new_desk: Callable[[], Desk]) -> dict[str, str | None]:
    result = {}
    for name, text in QUESTIONS.items():
        desk = new_desk()
        desk.add_note("m1", text)
        result[name] = desk.find_note("m1")
    return result


def differences(one: Callable[[], Desk], other: Callable[[], Desk]) -> list[str]:
    first, second = answers(one), answers(other)
    return [name for name in QUESTIONS if first[name] != second[name]]


# endregion: common


# region: known
# Accepted: the repaired connector still writes one note.
KNOWN: dict[str, str | None] = {"spaces at the end": "All good."}


def surprises(emulator: Callable[[], Desk], helpdesk: Callable[[], Desk]) -> list[str]:
    ours, real = answers(emulator), answers(helpdesk)
    new = [f"new: {n}" for n in QUESTIONS if real[n] != KNOWN.get(n, ours[n])]
    gone = [f"no longer there: {n}" for n in KNOWN if real[n] == ours[n]]
    return new + gone


# endregion: known
