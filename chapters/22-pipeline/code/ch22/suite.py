"""Six small tests, and a program that runs them on a computer. They really run."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from ch22.program import NEW_LINE, RUNS_FOR_ONE_TICKET, is_ours, note, play
from ch22.results import Result


class Skipped(Exception):
    pass


@dataclass(frozen=True)
class Setup:
    """What is tested, and what is installed on the computer that tests it."""

    installed: frozenset[str]
    first_line: str = NEW_LINE
    ours: Callable[[str], bool] = is_ours

    # region: needs
    def needs(self, part: str) -> None:
        if part not in self.installed:
            raise Skipped(f"no {part} here")

    # endregion: needs


def first_line(setup: Setup) -> str:
    text = note(setup.first_line, "Hello.")
    return "" if text.startswith(setup.first_line) else "another first line"


def draft(setup: Setup) -> str:
    text = note(setup.first_line, "Hello.")
    return "" if text.endswith("Hello.") else "the draft has changed"


def limit(setup: Setup) -> str:
    notes = len(play(setup.first_line, lambda text: False)) - 1
    return "" if notes == RUNS_FOR_ONE_TICKET else f"{notes} notes"


# region: one-note
def one_note(setup: Setup) -> str:
    """Returns what is wrong, or an empty text."""
    setup.needs("connector")
    notes = len(play(setup.first_line, setup.ours)) - 1
    return "" if notes == 1 else f"{notes} notes, not 1"


# endregion: one-note


def colleague(setup: Setup) -> str:
    setup.needs("connector")
    return "taken for ours" if setup.ours("Solved, see the firewall.") else ""


def file_names(setup: Setup) -> str:
    setup.needs("Windows")
    return ""  # the example has no computer with Windows


TESTS: dict[str, Callable[[Setup], str]] = {
    "first line": first_line,
    "draft unchanged": draft,
    "limit of runs": limit,
    "one note": one_note,
    "note of a colleague": colleague,
    "file names": file_names,
}


def run(setup: Setup, tests: dict[str, Callable[[Setup], str]] = TESTS) -> list[Result]:
    results = []
    for name, test in tests.items():
        try:
            problem = test(setup)
        except Skipped as skipped:
            results.append(Result(name, "skipped", str(skipped)))
        else:
            state = "failed" if problem else "passed"
            results.append(Result(name, state, problem))
    return results


PIPELINE = Setup(frozenset({"core"}))
COMPLETE = Setup(frozenset({"core", "connector"}))
