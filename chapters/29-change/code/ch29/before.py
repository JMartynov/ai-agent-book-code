"""The better version goes live: ``python -m ch29.before``."""

from __future__ import annotations

from .replace import choose
from .stream import SAVED, STREAM, count, new_agent, old_agent


def main() -> None:
    print(f"{len(SAVED)} saved tickets")
    print(f"  old version: {count(old_agent, SAVED, 'right')} right")
    print(f"  new version: {count(new_agent, SAVED, 'right')} right")
    live = choose(old_agent, new_agent, SAVED)
    print(f"Two weeks with the new version, {len(STREAM)} tickets")
    print(f"  right:          {count(live, STREAM, 'right')}")
    print(f"  false promises: {count(live, STREAM, 'false promise')}")
    print("The old version, with the same tickets")
    print(f"  right:          {count(old_agent, STREAM, 'right')}")
    print(f"  false promises: {count(old_agent, STREAM, 'false promise')}")


if __name__ == "__main__":
    main()
