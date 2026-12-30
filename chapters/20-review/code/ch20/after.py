"""The same work, with the comparison and a definition: ``python -m ch20.after``."""

from __future__ import annotations

from dataclasses import replace

from ch20 import defined
from ch20.findings import Finding, next_step
from ch20.patched import repair_2
from ch20.ticket import SITUATIONS, play

MESSAGE = "what is a message?"
WANTED = {
    "nothing else happens": 1,
    "a long text gets cut": 1,
    "colleague's note, before reminder": 1,
    "colleague's note, after reminder": 1,
    "second message, before reminder": 2,
    "second message, after reminder": 2,
}


def main() -> None:
    cut = Finding("a long text gets cut: two reminders", MESSAGE, "serious")
    lost = Finding("a second message gets no reminder", MESSAGE, "serious")
    late = Finding("reminder after a colleague's answer", "is it needed?", "small")

    print(f"round 1  {cut.what}\n  {next_step([cut], frozenset())}")
    cut = replace(cut, open=False)
    print(f"round 2  {lost.what}\n  {next_step([cut, lost], frozenset())}")
    lost = replace(lost, open=False)
    step = next_step([cut, lost, late], frozenset({MESSAGE}))
    print(f"round 3  {late.what}\n  {step}")

    print(f"\n{'reminders in one ticket':<34}wanted  repair 2  definition")
    for name, wanted in WANTED.items():
        read = SITUATIONS[name]
        old, new = len(play(repair_2, read)), len(play(defined.to_remind, read))
        print(f"{name:<34}{wanted:>6}{old:>10}{new:>12}")


if __name__ == "__main__":
    main()
