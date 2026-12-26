"""One backlog in three orders: ``python -m ch03.demo``."""

from __future__ import annotations

from ch03 import by_risk, by_size
from ch03.bad_news import answered_on
from ch03.tickets import NOTES, TICKETS, USERS, without_need


def main() -> None:
    plans = [
        by_size.order(TICKETS),
        by_risk.order(TICKETS),
        by_risk.order(without_need(TICKETS, "T10", "T06")),
    ]
    print(f"{'Ten invented tickets':41}{'Smallest':>9}{'Risk':>8}{'One need':>10}")
    print(f"{'':41}{'first':>9}{'first':>8}{'removed':>10}")
    for question in (NOTES, USERS):
        days = [answered_on(plan)[question] for plan in plans]
        print(f"{question:41}{days[0]:>9}{days[1]:>8}{days[2]:>10}")
    total = [sum(t.days for t in plan) for plan in plans]
    print(f"{'All work is done':41}{total[0]:>9}{total[1]:>8}{total[2]:>10}")


if __name__ == "__main__":
    main()
