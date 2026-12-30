"""The same version has to earn its customers: ``python -m ch29.after``."""

from __future__ import annotations

from .share import verdict
from .silent import Desk, Runner, silent_run
from .stream import STREAM, Agent, count, new_agent, old_agent, repaired_agent


def try_silently(new: Agent) -> None:
    for enough in (200, 400):
        desk = Desk()
        asked = STREAM[:enough]
        old_runner, new_runner = Runner(old_agent, set()), Runner(new, set())
        unheard = silent_run(asked, old_runner, new_runner, desk)
        word = verdict(unheard)
        print(f"  after {enough} tickets: {word}")
        if word.startswith("stop"):
            seen = [a for a in desk.written if a.result == "false promise"]
            print(f"  false promises in the tickets: {len(seen)}")
            return


def main() -> None:
    print("The new version, silent")
    try_silently(new_agent)
    print("With the repair, silent, counted from zero")
    try_silently(repaired_agent)
    print(f"  right:   {count(repaired_agent, STREAM, 'right')}")


if __name__ == "__main__":
    main()
