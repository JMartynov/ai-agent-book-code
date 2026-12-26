"""A new version, replaced at once or tried silently: ``python -m ch29.demo``."""

from __future__ import annotations

from .chance import stays_hidden
from .replace import choose, count
from .share import verdict
from .silent import Desk, Runner, silent_run
from .stream import STREAM, TEST_SET, new_agent, old_agent


def main() -> None:
    print(f"Test set, {len(TEST_SET)} questions")
    print(f"  old version: {count(old_agent, TEST_SET, 'right')} right")
    print(f"  new version: {count(new_agent, TEST_SET, 'right')} right")

    winner = choose(old_agent, new_agent, TEST_SET)
    print(f"\nReplaced at once, {len(STREAM)} tickets")
    print(f"  right:         {count(winner, STREAM, 'right')}")
    print(f"  old version:   {count(old_agent, STREAM, 'right')}")
    print(f"  false promise: {count(winner, STREAM, 'false promise')}")

    desk = Desk()
    old, new = Runner(old_agent, set()), Runner(new_agent, set())
    unheard = silent_run(STREAM, old, new, desk)
    promised = [a for a in desk.sent if a.result == "false promise"]
    print(f"\nSilent beside the old one, {len(STREAM)} tickets")
    print(f"  false promises to customers: {len(promised)}")
    print(f"  verdict: {verdict(unheard)}")

    print("\nChance that an error stays hidden")
    print(f"  {'tickets':<10}{'2 in 100':<11}2 in 1,000")
    for tickets in (20, 150, 1500):
        often, rare = stays_hidden(0.02, tickets), stays_hidden(0.002, tickets)
        print(f"  {tickets:<10}{often:<11.0%}{rare:.0%}")


if __name__ == "__main__":
    main()
