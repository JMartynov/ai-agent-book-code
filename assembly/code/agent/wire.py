"""The path of one ticket through all parts. Only this file knows all of them."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from . import change, knowledge, policy, prompt
from .answer import BadAnswer, check
from .desk import Event, FakeDesk, Ticket
from .ledger import Ledger, write_once
from .memory import Memory
from .model import ModelDown, ScriptedModel
from .run import Run, State

CHANGED = "the ticket has changed"  # the new message has its own event
FAILED = "failed"


# region: names
def named_by_run(run: Run, seen: Ticket) -> str:
    return f"{run.id}/note"


def named_by_message(run: Run, seen: Ticket) -> str:
    return f"{seen.org}/{seen.id}/{seen.asked[-1].id}/v1/note"


# endregion: names


@dataclass
class Parts:
    desk: FakeDesk
    model: ScriptedModel
    name_the_write: Callable[[Run, Ticket], str] = named_by_message
    ledger: Ledger = field(default_factory=dict)
    memory: Memory = field(default_factory=Memory)
    ai_is_on: Callable[[], bool] = lambda: True


# region: walk
def walk(parts: Parts, event: Event, run: Run) -> str:
    if change.is_echo(event):
        return "our own note"
    seen = parts.desk.read(event.ticket)
    asked = " ".join(message.text for message in seen.asked)
    run.go(State.INVESTIGATE)
    articles = knowledge.search(seen.org, asked)
    run.go(State.DECIDE)
    if why := policy.needs_a_person(asked):
        text = f"For a person: {why}. {listed(articles)}"
    else:
        text = think(parts, seen, articles)
    if change.has_changed(seen, parts.desk):
        return CHANGED
    run.go(State.WRITE)
    step = parts.name_the_write(run, seen)
    return write_once(parts.ledger, step, parts.desk, seen.id, text)


# endregion: walk


# region: think
def think(parts: Parts, seen: Ticket, articles: dict[str, str]) -> str:
    if not parts.ai_is_on():
        return f"AI is off. {listed(articles)}"
    try:
        question = prompt.build(seen, articles, parts.memory.about(seen.org))
        answer = check(parts.model.answer(question), articles)
        return f"Draft: {answer.text} Source: {answer.source}"
    except (ModelDown, BadAnswer) as problem:
        return f"No draft ({type(problem).__name__}). {listed(articles)}"


# endregion: think


def listed(articles: dict[str, str]) -> str:
    return f"Articles: {', '.join(articles) or 'none'}"


def handle(parts: Parts, event: Event, run: Run) -> Run:
    """Whatever happens, except a crash of the program, there is a record."""
    try:
        run.outcome = str(walk(parts, event, run))
    except Exception as problem:
        run.outcome = f"{FAILED}: {type(problem).__name__}"
    run.go(State.RECORD)
    return run
