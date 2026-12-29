"""The second version: anyone can stop it, and only the record can say yes."""

from __future__ import annotations

import re

from ch10.gates import list_gate, note_gate
from ch10.policy import topic_signals
from ch10.subjects import scan_signals
from ch10.tickets import SUPPORT, Answer, Record


# region: judge
def judge(ticket: str, answer: Answer, record: Record) -> tuple[str, list[str]]:
    signals = [
        *scan_signals(ticket),
        *scan_signals(answer.text),  # the gaps are still open
        *topic_signals(answer.topic),
    ]
    if "{users}" in answer.text:
        return list_gate(signals, answer.role, record.role)
    return note_gate(signals)


# endregion: judge


# region: handle
def handle(
    ticket: str, answer: Answer, record: Record, notes: list[str], people: list[str]
) -> None:
    action, reasons = judge(ticket, answer, record)
    text = answer.text.replace("{sign_in}", SUPPORT)
    if action != "go on":
        people.append(", ".join(reasons))
    elif re.search(r"[{}]", text.replace("{users}", "")):
        people.append("a gap that nobody can fill")
    else:
        notes.append(text.replace("{users}", ", ".join(record.users)))


# endregion: handle
