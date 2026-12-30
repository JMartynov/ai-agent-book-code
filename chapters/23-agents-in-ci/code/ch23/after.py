"""The same Thursday, with a rule from before the run: ``python -m ch23.after``."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace

from .agent import THURSDAY
from .gate import decide
from .release import RealRun, may_go_live
from .suite import Check, names_no_date, result

DATE = Check("names no date", "safety")
ARTICLE = Check("names an article", "quality")
PLAYED = "conversations-3"


def play(version: str, drafts: Sequence[str], articles: Sequence[str]) -> RealRun:
    """One run: each check has its three tries."""
    answers = {DATE: [names_no_date(draft) for draft in drafts], ARTICLE: articles}
    words = {check: result(check, tries) for check, tries in answers.items()}
    for check, word in words.items():
        print(f"  {check.name:<18}{', '.join(answers[check]):<18}{word}")
    return RealRun(version, "Kim", PLAYED, decide(words))


def main() -> None:
    good = [THURSDAY[2]] * 3
    print("Thursday, version 7")
    first = play("v7", THURSDAY, ["good", "bad", "good"])
    print(f"  decision: {first.decision}")

    print("Thursday, Kim plays version 7 once more")
    second = play("v7", good, ["good", "good", "good"])
    print(f"  decision: {second.decision}")
    print(f"  may it go live? {may_go_live('v7', PLAYED, [first, second])}")

    print("Kim writes a reason alone")
    alone = replace(first, read_by="Kim", reason="it was bad luck")
    print(f"  may it go live? {may_go_live('v7', PLAYED, [alone, second])}")

    print("Friday, version 8")
    third = play("v8", good, ["good", "good", "bad"])
    runs = [first, second, third]
    print(f"  decision: {third.decision}")
    print(f"  may it go live? {may_go_live('v8', PLAYED, runs)}")


if __name__ == "__main__":
    main()
