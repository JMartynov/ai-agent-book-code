"""Checks that each connector must pass."""

from __future__ import annotations

from collections.abc import Callable

from .contract import Desk

NewDesk = Callable[[], Desk]
SAMPLE = "✔ yes ✘ no"


# region: checks
def opening_is_no_change(desk: Desk) -> str | None:
    before = desk.version()
    desk.is_opened()
    if desk.version() != before:
        return "opening the ticket looks like a change"
    return None


def lost_characters_are_declared(desk: Desk) -> str | None:
    desk.add_note(SAMPLE)
    lost = set(SAMPLE) - set(desk.note()) - desk.capabilities.loses
    if lost:
        return f"{' '.join(sorted(lost))} is lost, and nobody is told"
    return None


def no_field_is_ignored(desk: Desk) -> str | None:
    if desk.set_field("tags", "new") and desk.field("tags") != "new":
        return "a field was ignored, and the answer was yes"
    return None


# endregion: checks

ALL = (opening_is_no_change, lost_characters_are_declared, no_field_is_ignored)


def problems(new_desk: NewDesk) -> list[str]:
    results = [check(new_desk()) for check in ALL]
    return [problem for problem in results if problem]
