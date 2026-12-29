"""Four helpdesks at the gate: ``python -m ch03.gate_demo``. Not in the chapter."""

from __future__ import annotations

from ch03.checks import HELPDESKS, look_at
from ch03.gate import Limits, decide

NOTES = {True: "yes", False: "no", None: "not checked"}


def main() -> None:
    print("Twenty invented support tickets, and no agent yet")
    print(f"{'':12}{'Rule':>5}{'Search':>8}  {'Internal notes':16}Decision")
    for desk in HELPDESKS:
        seen = look_at(desk)
        print(
            f"{desk.name:12}{seen.answered_by_a_rule:>5}{seen.right_article_found:>8}"
            f"  {NOTES[seen.internal_notes]:16}{decide(seen, Limits())}"
        )


if __name__ == "__main__":
    main()
