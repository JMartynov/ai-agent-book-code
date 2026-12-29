"""The second version and four tickets: ``python -m ch10.after``."""

from __future__ import annotations

from ch10.careful_agent import handle
from ch10.tickets import (
    ADMINISTRATOR,
    CLAIM,
    CLAIM_ANSWER,
    MONEY,
    MONEY_ANSWER,
    NOT_ACTIVE,
    NOT_ACTIVE_ANSWER,
    USER,
    Answer,
    Record,
)


def show(ticket: str, answer: Answer, record: Record) -> None:
    notes: list[str] = []
    people: list[str] = []
    handle(ticket, answer, record, notes, people)
    claimed = answer.role or "not named"
    print(ticket)
    print(f"  the model says:     role {claimed}, topic {answer.topic}")
    print(f"  the helpdesk says:  role {record.role}")
    print(f"  internal note:      {notes[0] if notes else 'none'}")
    print(f"  for a person:       {people[0] if people else 'nothing'}")


def main() -> None:
    show(CLAIM, CLAIM_ANSWER, USER)
    show(CLAIM, CLAIM_ANSWER, ADMINISTRATOR)
    show(MONEY, MONEY_ANSWER, USER)
    show(NOT_ACTIVE, NOT_ACTIVE_ANSWER, USER)


if __name__ == "__main__":
    main()
