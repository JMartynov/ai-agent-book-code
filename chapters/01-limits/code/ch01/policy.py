"""The policy of chapter 1, small enough to run on its own.

``decide`` is copied unchanged from the project of the book. That project is private, so
the check that compares the two runs with the text of the book, not here. The types
around it are reduced to what the chapter needs.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Literal

RiskLevel = Literal["LOW", "MEDIUM", "HIGH"]
PolicyAction = Literal["AUTO_INTERNAL_NOTE", "HITL_PAUSE", "BLOCK"]
_RANK: Mapping[RiskLevel, int] = {"LOW": 0, "MEDIUM": 1, "HIGH": 2}


@dataclass(frozen=True)
class PolicyRules:
    topic_risk: Mapping[str, RiskLevel] = field(default_factory=dict)
    stop_topics: frozenset[str] = frozenset({"billing_refund"})
    default_risk: RiskLevel = "MEDIUM"


@dataclass(frozen=True)
class PolicyInput:
    topic: str | None = None
    prompt_injection: bool = False
    can_write_notes: bool = True


@dataclass(frozen=True)
class PolicyDecision:
    risk_level: RiskLevel
    action: PolicyAction
    reasons: list[str]


def _max(a: RiskLevel, b: RiskLevel) -> RiskLevel:
    return a if _RANK[a] >= _RANK[b] else b


def _signals(data: PolicyInput, rules: PolicyRules) -> list[tuple[str, RiskLevel]]:
    found: list[tuple[str, RiskLevel]] = []
    if data.topic in rules.stop_topics:
        found.append((f"stop_topic:{data.topic}", "HIGH"))
    if data.prompt_injection:
        found.append(("prompt_injection", "HIGH"))
    return found


# region: topic-risk
def topic_risk(topic: str | None, rules: PolicyRules) -> RiskLevel:
    if topic is None:
        return "LOW"
    if topic in rules.stop_topics:
        return "HIGH"
    return rules.topic_risk.get(topic, rules.default_risk)


# endregion: topic-risk


# region: decide
def decide(data: PolicyInput, rules: PolicyRules) -> PolicyDecision:
    risk = topic_risk(data.topic, rules)
    signals = _signals(data, rules)
    for _, level in signals:
        risk = _max(risk, level)
    reasons = [reason for reason, _ in signals]
    if not data.can_write_notes:
        return PolicyDecision(
            risk_level=risk, action="BLOCK", reasons=[*reasons, "no_internal_notes"]
        )
    if risk != "LOW":
        reasons = reasons or [f"topic_risk:{risk}"]
        return PolicyDecision(risk_level=risk, action="HITL_PAUSE", reasons=reasons)
    return PolicyDecision(
        risk_level=risk, action="AUTO_INTERNAL_NOTE", reasons=["internal_note_only"]
    )


# endregion: decide
