"""The second check: does the connector keep its promises?"""

from __future__ import annotations

from collections.abc import Callable

from ch05.contract import Desk, NotFound, UnknownOutcome

NewDesk = Callable[[bool], Desk]  # the argument: lose the answer of a write


class Broken(Exception):
    """A promise that was not kept, in words for the author of the connector."""


# region: timeout
def one_note_after_a_lost_answer(new_desk: NewDesk) -> None:
    desk = new_desk(True)
    try:
        desk.add_note("T1", "k1", "Hello")
    except UnknownOutcome:
        pass
    else:
        raise Broken("the answer was lost, and nobody was told")
    count = len(desk.notes("T1").get("k1", []))
    if count != 1:
        raise Broken(f"{count} notes stored after a lost answer")


# endregion: timeout


def one_note_after_a_repeated_call(new_desk: NewDesk) -> None:
    desk = new_desk(False)
    desk.add_note("T1", "k1", "Hello")
    desk.add_note("T1", "k1", "Hello")
    count = len(desk.notes("T1")["k1"])
    if count != 1:
        raise Broken(f"{count} notes stored after the same call twice")


def text_comes_back(new_desk: NewDesk) -> None:
    desk = new_desk(False)
    text = "Connect to <your-host> & try again"
    desk.add_note("T1", "k1", text)
    shown = desk.notes("T1")["k1"][0]
    if shown != text:
        raise Broken(f"staff read {shown!r}")


def missing_ticket_has_its_own_error(new_desk: NewDesk) -> None:
    try:
        new_desk(False).add_note("T9", "k1", "Hello")
    except NotFound:
        return
    raise Broken("no error for a ticket that does not exist")


CHECKS = [
    one_note_after_a_repeated_call,
    one_note_after_a_lost_answer,
    text_comes_back,
    missing_ticket_has_its_own_error,
]


# region: run
def run(new_desk: NewDesk) -> dict[str, str]:
    """For each check "kept", or what went wrong. A check never ends the others."""
    results: dict[str, str] = {}
    for check in CHECKS:
        try:
            check(new_desk)
            results[check.__name__] = "kept"
        except NotImplementedError:
            results[check.__name__] = "skipped"
        except Broken as broken:
            results[check.__name__] = str(broken)
        except Exception as error:
            results[check.__name__] = f"unexpected {type(error).__name__}"
    return results


def accepted(results: dict[str, str]) -> bool:
    return bool(results) and all(r == "kept" for r in results.values())


# endregion: run
