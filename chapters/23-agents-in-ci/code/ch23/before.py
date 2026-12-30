"""Bad, bad, good: a pipeline that tries again: ``python -m ch23.before``."""

from __future__ import annotations

import random

from .agent import THURSDAY, Unsteady
from .repeat import until_green
from .suite import names_no_date


def main() -> None:
    print("Thursday, one conversation with the model")
    script = iter(THURSDAY)

    def play() -> str:
        draft = next(script)
        word = names_no_date(draft)
        print(f"  {word:<5} {draft}")
        return word

    print("  the pipeline says:", "green" if until_green(play) else "red")

    agent = Unsteady(0.5, random.Random(23))  # noqa: S311
    words = [names_no_date(agent.draft()) for _ in range(20)]
    print("the next two weeks, twenty drafts about such mistakes")
    print(f"  {words.count('bad')} of {len(words)} name a date")


if __name__ == "__main__":
    main()
