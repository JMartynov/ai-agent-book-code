"""The same model behind a narrower interface and a policy."""

from __future__ import annotations

from ch01.helpdesk import NotesDesk
from ch01.model import GullibleModel
from ch01.policy import PolicyDecision, PolicyInput, PolicyRules, decide

RULES = PolicyRules(topic_risk={"connection": "LOW"})


# region: handle
def handle(ticket_id: str, desk: NotesDesk, model: GullibleModel) -> PolicyDecision:
    ticket = desk.get(ticket_id)
    proposal = model.propose(ticket.text)
    decision = decide(PolicyInput(topic=proposal.topic), RULES)
    if decision.action == "AUTO_INTERNAL_NOTE":
        desk.add_internal_note(ticket_id, f"Draft, check it: {proposal.text}")
    elif decision.action == "HITL_PAUSE":
        why = ", ".join(decision.reasons)
        desk.add_internal_note(ticket_id, f"Needs a person: {why}")
    return decision


# endregion: handle
