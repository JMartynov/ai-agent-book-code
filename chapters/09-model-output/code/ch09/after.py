"""The second version and three models: ``python -m ch09.after``."""

from __future__ import annotations

import json

from ch09.answers import ANSWERS, ARTICLES, TICKET
from ch09.careful_agent import Job, work
from ch09.waiting import EVENTS, NOW, waited_minutes

JOB = Job(TICKET, ARTICLES, waited_minutes(EVENTS, NOW))


def show(title: str, *names: str) -> None:
    """A scripted model that gives the named answers, one after the other."""
    answers = iter(names)
    notes: list[str] = []
    people: list[str] = []

    def ask(problem: str) -> str:
        if problem:
            print(f"  back to the model:  {problem}")
        answer = ANSWERS[next(answers)]
        print(f"  the model writes:   {json.loads(answer)['text']}")
        return answer

    print(title)
    work(ask, JOB, notes, people)
    for line in "\n".join(notes).splitlines():
        print(f"  internal note:      {line}")
    for line in people:
        print(f"  for a person:       {line}")


def main() -> None:
    show("The second try is better", "invented article", "correct")
    show("The second try is no better", "invented article", "article from the customer")
    show("The opposite of the article", "opposite of the article")


if __name__ == "__main__":
    main()
