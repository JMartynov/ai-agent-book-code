"""A gate with numbers that were written down before the results."""

from __future__ import annotations

from dataclasses import dataclass


# region: evidence
@dataclass(frozen=True)
class Evidence:
    """Results for twenty old tickets. None means: nobody has looked."""

    answered_by_a_rule: int | None
    right_article_found: int | None
    internal_notes: bool | None


@dataclass(frozen=True)
class Limits:
    a_rule_is_enough: int = 15
    search_is_good_enough: int = 12


# endregion: evidence


# region: decide
def decide(evidence: Evidence, limits: Limits) -> str:
    rule, found = evidence.answered_by_a_rule, evidence.right_article_found
    if evidence.internal_notes is False:
        return "STOP"  # every draft would reach the customer, also one from a rule
    if rule is None or found is None or evidence.internal_notes is None:
        return "NOT ENOUGH EVIDENCE"
    if rule >= limits.a_rule_is_enough:
        return "PIVOT: write the rule, not the agent"
    if found < limits.search_is_good_enough:
        return "PIVOT: repair the articles first"
    return "GO"


# endregion: decide
