"""The shared checks: does a connector keep its promises?"""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

from ch05.contract import Desk, NotFound, UnknownOutcome


# region: helpdesk
class CheckedHelpdesk(Protocol):
    """What each connector brings for the checks, besides itself."""

    def screen(self, ticket: str) -> list[str]:
        """The notes as a colleague reads them."""

    def lose_next_answer(self) -> None:
        """Store the next note, but let the answer get lost."""


# endregion: helpdesk

Setup = Callable[[], tuple[Desk, CheckedHelpdesk]]


class CannotCheck(Exception):
    """The helpdesk behind the connector cannot do what a check needs."""


class Broken(Exception):
    """A promise that was not kept, in words for the author of the connector."""


# region: text
def the_text_arrives_whole(desk: Desk, helpdesk: CheckedHelpdesk) -> None:
    text = "Connect to <your-host> & try again"
    desk.add_internal_note("T1", "k1", text)
    shown = helpdesk.screen("T1")
    if shown != [text]:
        raise Broken(f"a colleague reads {shown}")


# endregion: text


def the_same_call_twice_is_one_note(desk: Desk, helpdesk: CheckedHelpdesk) -> None:
    desk.add_internal_note("T1", "k1", "Hello")
    desk.add_internal_note("T1", "k1", "Hello")
    count = len(helpdesk.screen("T1"))
    if count != 1:
        raise Broken(f"{count} notes after the same call twice")


# region: lost
def a_lost_answer_is_reported(desk: Desk, helpdesk: CheckedHelpdesk) -> None:
    helpdesk.lose_next_answer()
    try:
        desk.add_internal_note("T1", "k1", "Hello")
    except UnknownOutcome:
        pass
    else:
        raise Broken("the answer got lost, and nobody was told")
    count = len(helpdesk.screen("T1"))
    if count != 1:
        raise Broken(f"{count} notes after a lost answer")
    if not desk.has_note("T1", "k1"):
        raise Broken("the note is stored, and has_note does not find it")


# endregion: lost


def a_missing_ticket_has_its_own_error(desk: Desk, helpdesk: CheckedHelpdesk) -> None:
    try:
        desk.add_internal_note("T9", "k1", "Hello")
    except NotFound:
        return
    except Exception as error:
        raise Broken(f"{type(error).__name__} instead of NotFound") from error
    raise Broken("no error for a ticket that does not exist")


CHECKS = [
    the_text_arrives_whole,
    the_same_call_twice_is_one_note,
    a_lost_answer_is_reported,
    a_missing_ticket_has_its_own_error,
]


# region: run
def run(setup: Setup) -> dict[str, str]:
    """For each check "kept", or what went wrong. A check never ends the others."""
    results: dict[str, str] = {}
    for check in CHECKS:
        try:
            check(*setup())
            results[check.__name__] = "kept"
        except CannotCheck:
            results[check.__name__] = "skipped"
        except Broken as broken:
            results[check.__name__] = str(broken)
        except Exception as error:
            results[check.__name__] = f"unexpected {type(error).__name__}"
    return results


# endregion: run


# region: accepted
def accepted(results: dict[str, str]) -> bool:
    return bool(results) and all(r == "kept" for r in results.values())


# endregion: accepted
