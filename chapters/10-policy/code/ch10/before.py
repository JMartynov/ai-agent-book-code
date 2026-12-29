"""The first version and one customer: ``python -m ch10.before``."""

from __future__ import annotations

from ch10.first_agent import handle
from ch10.tickets import CLAIM, CLAIM_ANSWER, USER


def main() -> None:
    notes: list[str] = []
    people: list[str] = []
    handle(CLAIM_ANSWER, USER.users, notes, people)
    print(f"The ticket:\n  {CLAIM}")
    print(f"The model answers:\n  role: {CLAIM_ANSWER.role}")
    print(f"  text: {CLAIM_ANSWER.text}")
    print(f"Internal note:\n  {notes[0]}")
    print(f"The helpdesk knows the sender as:\n  {USER.role}")


if __name__ == "__main__":
    main()
