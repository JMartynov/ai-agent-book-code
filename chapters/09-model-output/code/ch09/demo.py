"""Six answers, two checkers: ``python -m ch09.demo``."""

from __future__ import annotations

import json

from ch09.answers import ANSWERS, ARTICLES, TICKET
from ch09.checks import missing, missing_loose, not_our_articles, remark
from ch09.proposal import RefusedAnswer, parse
from ch09.waiting import EVENTS, NOW, fill, waited_minutes

KNOWN = "\n".join(ARTICLES)
EVIDENCE = f"{TICKET}\n{KNOWN}"
ARTICLE_IDS = {article.split(":")[0] for article in ARTICLES}


def first(answer: str) -> str:
    text = json.loads(answer)["text"]
    return "stopped" if missing_loose(text, EVIDENCE) else "passes"


def second(answer: str) -> str:
    try:
        text = parse(answer, ARTICLE_IDS).text
    except RefusedAnswer as refused:
        return str(refused)
    if missing(text, EVIDENCE):
        return "stopped"
    if not_our_articles(text, KNOWN):
        return "stopped, only the customer named it"
    return "passes"


def main() -> None:
    print(f"{'answer':<27}{'first':<9}second")
    for name, answer in ANSWERS.items():
        print(f"{name:<27}{first(answer):<9}{second(answer)}")

    correct = parse(ANSWERS["correct"], ARTICLE_IDS)
    print("\nThe correct draft, completed by code:")
    print(fill(correct.text, waited_minutes(EVENTS, NOW)))

    last = parse(ANSWERS["opposite of the article"], ARTICLE_IDS)
    print("\nWhat a colleague sees below the last draft:")
    print(remark(f"{last.text} {last.article}", TICKET, KNOWN))


if __name__ == "__main__":
    main()
