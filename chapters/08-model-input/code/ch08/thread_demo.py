"""One long ticket, shortened in three ways: ``python -m ch08.thread_demo``."""

from __future__ import annotations

from ch08.thread import THREAD, cut_old, keep, scripted_summary


def main() -> None:
    print(f"Only the newest\n{cut_old(THREAD)}")
    print(f"\nA summary\n{scripted_summary(THREAD)}")
    print(f"\nWord for word\n{keep(THREAD)}")


if __name__ == "__main__":
    main()
