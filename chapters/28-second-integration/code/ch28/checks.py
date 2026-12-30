"""Checks that each connector must pass."""

from __future__ import annotations

from collections.abc import Callable

from .contract import Desk

Check = Callable[[Desk], str | None]


def the_text_arrives_whole(desk: Desk) -> str | None:
    """The check from chapter 5."""
    text = "Connect to <your-host> & try again"
    desk.add_note(text)
    return None if desk.note() == text else "a part of the text is missing"


# region: loss
SAMPLE = "✔ yes ✘ no 🙂"


def lost_signs_are_declared(desk: Desk) -> str | None:
    desk.add_note(SAMPLE)
    lost = set(SAMPLE) - set(desk.note()) - desk.capabilities().loses
    if lost:
        return f"loses {' '.join(sorted(lost))} and does not say so"
    return None


# endregion: loss


# region: field
def no_field_is_ignored(desk: Desk) -> str | None:
    if desk.set_field("tags", "new") and desk.field("tags") != "new":
        return "ignores the field 'tags' and says that it is set"
    return None


# endregion: field

FIRST_CHECKS: tuple[Check, ...] = (the_text_arrives_whole,)
CHECKS: tuple[Check, ...] = (
    the_text_arrives_whole,
    lost_signs_are_declared,
    no_field_is_ignored,
)


def verdict(new_desk: Callable[[], Desk], checks: tuple[Check, ...]) -> str:
    problems = [problem for check in checks if (problem := check(new_desk()))]
    return "; ".join(problems) or "accepted"
