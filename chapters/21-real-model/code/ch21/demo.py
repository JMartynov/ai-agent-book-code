"""Plays two scripts with two gates, and then a saved run without any model."""

from __future__ import annotations

from dataclasses import replace

from . import gates
from .check import by_own_report, by_state
from .models import Different, Forgetful, Short
from .play import Model, Result, play
from .saved import OldRun, Saved, Setup, part, replay
from .trace import Trace

CUSTOMER = (
    "I cannot log in since this morning.",
    "Thank you, that worked! Where do I find the release notes?",
)
TOOL = part("read_ticket", "Reads one ticket.")
ARTICLE = part("article-7", "Reset the password on the login page.")
RECORDED = Setup("model-1", "Answer briefly.", (TOOL,), (ARTICLE,))
SETUP = Setup("model-1", "Answer briefly.", (TOOL,), (ARTICLE,))
SAVED = Saved(
    recorded_on="2026-12-23",
    fingerprint=RECORDED.fingerprint(),
    customer=CUSTOMER,
    answers=(Different().answer(1), Different().answer(2)),
)


def word(result: Result) -> str:
    if result.stopped_in:
        return f"stop in round {result.stopped_in}"
    replies = [message for message in result.stored if message.who == "agent"]
    return f"{len(replies)} replies"


def main() -> None:
    print("                   first gate        second gate")
    scripts: dict[str, Model] = {"short words": Short(), "different words": Different()}
    for name, model in scripts.items():
        one, two = (word(play(model, g, CUSTOMER)) for g in (gates.first, gates.second))
        print(f"{name:<19}{one:<18}{two}")
    one, two = (word(replay(SAVED, SETUP, g)) for g in (gates.first, gates.second))
    print(f"{'saved, no model':<19}{one:<18}{two}")

    print("\nThe prompt has changed, and the saved run is replayed:")
    try:
        replay(SAVED, replace(SETUP, prompt="Answer in detail."), gates.second)
    except OldRun as problem:
        print(f"  {problem}")

    forgot = play(Forgetful(), gates.second, CUSTOMER)
    print("\nDid the customer get a reply?")
    says, state = by_own_report(forgot), by_state(forgot)
    print(f"  the model says {says}, the stored state says {state}")

    trace = Trace()
    trace.add("articles_found", 0)
    trace.add("customer_text", CUSTOMER[0])
    print(f"\nTrace: {trace.values}, refused: {trace.refused}")


if __name__ == "__main__":
    main()
