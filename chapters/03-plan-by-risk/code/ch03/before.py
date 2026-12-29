"""The easy tasks first, until the bad news: ``python -m ch03.before``."""

from __future__ import annotations

from itertools import accumulate

from ch03 import by_size
from ch03.tasks import NOTES, TASKS, Task


def show_until_the_no(plan: list[Task]) -> None:
    """Print the finished tasks up to the one that brings the bad news.

    In this story, the new helpdesk has no internal notes, so the answer is "no".
    """
    last_days = list(accumulate(t.days for t in plan))
    print("day  finished")
    for day, task in zip(last_days, plan, strict=True):
        print(f"{day:>3}  {task.title}")
        if task.could_stop_us == NOTES:
            print(f"     {NOTES} NO")
            print(f"{last_days[-1] - day} of {last_days[-1]} days are left.")
            return


def main() -> None:
    show_until_the_no(by_size.order(TASKS))


if __name__ == "__main__":
    main()
