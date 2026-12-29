"""All runs, and the six answers in one table: ``python -m ch09.demo``."""

from __future__ import annotations

from ch09 import after, before, values
from ch09.answers import ANSWERS
from ch09.careful_agent import check
from ch09.proposal import RefusedAnswer


def verdict(answer: str) -> str:
    try:
        check(answer, after.JOB)
    except RefusedAnswer as refused:
        return f"refused, {refused}: {refused.value}"
    return "passes"


def main() -> None:
    print("AN ANSWER THAT NOBODY CHECKS")
    before.main()
    print("\nPARTS OF A VALUE, OR THE WHOLE")
    values.main()
    print("\nSIX ANSWERS")
    for name, answer in ANSWERS.items():
        print(f"{name:<27}{verdict(answer)}")
    print("\nONE MORE TRY, THEN A PERSON")
    after.main()


if __name__ == "__main__":
    main()
