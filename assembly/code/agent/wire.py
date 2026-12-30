"""The path of one ticket through all parts. Only this file knows all of them."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field

from . import change, knowledge, policy, prompt
from .answer import BadAnswer, check
from .desk import BadTicket, Event, FakeDesk, Ticket
from .ledger import Ledger, Written, write_once
from .memory import Memory
from .model import ModelDown, ScriptedModel
from .run import Run, State

CHANGED = "the ticket has changed"  # the change has its own report
UNREADABLE = "the ticket cannot be read"
STOPPED = "stopped"


# region: by-run
def named_by_run(run: Run, seen: Ticket) -> str:
    return f"{run.id}/note"


# endregion: by-run


def named_by_count(run: Run, seen: Ticket) -> str:
    return f"{seen.id}/after message {len(seen.messages)}/note"


def named_by_question(run: Run, seen: Ticket) -> str:
    return f"{seen.id}/{seen.version}/note"


@dataclass
class Parts:
    desk: FakeDesk
    model: ScriptedModel
    name_the_write: Callable[[Run, Ticket], str] = named_by_question
    memory: Memory = field(default_factory=Memory)
    ai_is_on: Callable[[], bool] = lambda: True
    # The rest stands for tables on a disk, like the queue of the helpdesk. A crash of
    # the program does not empty them.
    ledger: Ledger = field(default_factory=dict)
    answered: dict[str, str] = field(default_factory=dict)
    runs: list[Run] = field(default_factory=list)
    starts: Counter[str] = field(default_factory=Counter)
    people: list[str] = field(default_factory=list)
    operators: list[str] = field(default_factory=list)
    stopped: str = ""  # the last problem that stopped the work


# region: walk
def walk(parts: Parts, event: Event, run: Run) -> str:
    seen = parts.desk.read(event.ticket)
    if change.is_echo(seen, parts.answered):
        return "nothing new"
    run.go(State.INVESTIGATE)
    articles = knowledge.search(seen.customer, said_in(seen))
    run.go(State.DECIDE)
    text = think(parts, seen, articles)
    if change.has_changed(seen, parts.desk):
        return CHANGED
    run.go(State.WRITE)
    step = parts.name_the_write(run, seen)
    result = write_once(parts.ledger, step, parts.desk, seen.id, text)
    if result is Written.DONE:
        parts.answered[seen.id] = seen.version
    return result


# endregion: walk


def think(parts: Parts, seen: Ticket, articles: dict[str, str]) -> str:
    listed = f"Articles: {', '.join(articles) or 'none'}"
    if why := policy.needs_a_person(said_in(seen)):
        return f"For a person: {why}. {listed}"
    if not parts.ai_is_on():
        return f"AI is off. {listed}"
    try:
        question = prompt.build(seen, articles, parts.memory.about(seen.customer))
        answer = check(parts.model.answer(question), articles)
    except (ModelDown, BadAnswer) as problem:
        return f"No draft ({type(problem).__name__}), a person decides. {listed}"
    if why := policy.needs_a_person(answer.text):
        return f"For a person: {why}. {listed}"
    return f"Draft: {answer.text} Source: {answer.source}"


def said_in(seen: Ticket) -> str:
    return "\n".join(message.text for message in seen.question)


def handle(parts: Parts, event: Event, run: Run) -> str:
    """Whatever happens, except a crash of the program, the run gets an outcome."""
    try:
        outcome = str(walk(parts, event, run))
    except BadTicket:
        outcome = UNREADABLE
    except Exception as problem:  # the helpdesk is gone, or our code is wrong
        outcome = f"{STOPPED}: {type(problem).__name__}"
    run.close(outcome)
    return outcome
