"""The same questions to the emulator and to the product."""

from __future__ import annotations

from collections.abc import Callable

from ch17.desks import Emulator

QUESTIONS = {
    "plain text": "Thank you. All good.",
    "letters with marks": "Grüße aus Köln",
    "a picture sign": "Danke, gut 🙂",
    "a long text": "x" * 300,
}


# region: common
def answers(new_desk: Callable[[], Emulator]) -> dict[str, str | None]:
    result = {}
    for name, text in QUESTIONS.items():
        desk = new_desk()
        desk.add_note("m1", text)
        result[name] = desk.find_note("m1")
    return result


def differences(
    one: Callable[[], Emulator], other: Callable[[], Emulator]
) -> list[str]:
    first, second = answers(one), answers(other)
    return [name for name in QUESTIONS if first[name] != second[name]]


# endregion: common
