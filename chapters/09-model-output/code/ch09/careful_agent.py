"""The second version: an answer is a claim until code or a person has checked it."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from ch09.checks import missing, not_our_articles, remark
from ch09.proposal import Draft, RefusedAnswer, parse
from ch09.waiting import fill


@dataclass(frozen=True)
class Job:
    ticket: str
    articles: list[str]
    waited: int


# region: check
def check(answer: str, job: Job) -> Draft:
    ours = {article.split(":")[0] for article in job.articles}
    draft = parse(answer, ours)
    if unknown := missing(draft.text, "\n".join([job.ticket, *job.articles])):
        raise RefusedAnswer("a value without a source", ", ".join(unknown))
    if foreign := not_our_articles(draft.text, ours):
        raise RefusedAnswer("an article that we did not give", ", ".join(foreign))
    return draft


# endregion: check


# region: work
def work(
    ask: Callable[[str], str], job: Job, notes: list[str], people: list[str]
) -> None:
    """``ask`` gets the last problem, or an empty text, and returns an answer."""
    problem, reasons = "", []
    for _ in range(2):
        try:
            draft = check(ask(problem), job)
            text = fill(draft.text, job.waited)
        except RefusedAnswer as refused:
            problem = f"{refused}: {refused.value}"
            reasons.append(str(refused))
        else:
            notes.append(note(text, draft, job, reasons))
            return
    people.append(f"No draft. Refused twice: {', '.join(reasons)}")


# endregion: work


def note(text: str, draft: Draft, job: Job, reasons: list[str]) -> str:
    values = f"{text} {draft.article}"
    lines = [text, remark(values, job.ticket, "\n".join(job.articles))]
    if reasons:
        lines.append(f"An earlier answer was refused: {', '.join(reasons)}.")
    return "\n".join(lines)
