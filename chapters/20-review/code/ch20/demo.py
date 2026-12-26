"""Shows two repairs, and what a definition changes."""

from __future__ import annotations

from dataclasses import replace

from . import defined, first, patched
from .findings import Finding, next_step
from .ticket import CASES, play

VERSIONS = {
    "first version": first.to_answer,
    "after the repair": patched.to_answer,
    "with a definition": defined.to_answer,
}
WANTED = {"shortened": [1], "late reply": [1, 2], "internal note": [1]}
CAUSE = "which message?"


def word(case: str, answered: list[int]) -> str:
    if answered == WANTED[case]:
        return "ok"
    if len(answered) < len(WANTED[case]):
        return "no answer"
    return "extra note" if len(set(answered)) == len(answered) else "two notes"


def main() -> None:
    print("Version             " + "".join(f"{case:<13}" for case in CASES).rstrip())
    for name, version in VERSIONS.items():
        words = [word(case, play(version, reads)) for case, reads in CASES.items()]
        print(f"{name:<20}" + "".join(f"{text:<13}" for text in words).rstrip())

    one = Finding("1", CAUSE, "major")
    two = Finding("2", CAUSE, "major")
    print("\nround 1 finds two notes")
    print(f"  {next_step([one], frozenset())}")
    print("round 2 finds a lost reply")
    closed = replace(one, open=False)
    print(f"  {next_step([closed, two], frozenset())}")


if __name__ == "__main__":
    main()
