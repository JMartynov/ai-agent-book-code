"""Two actions, and what each one needs before it may happen."""

from __future__ import annotations

from ch10.policy import decide
from ch10.roles import role_signals_v2


# region: gates
def note_gate(signals: list[str]) -> tuple[str, list[str]]:
    """A colleague checks the draft. No reason to stop is enough."""
    return decide(signals)


def list_gate(
    signals: list[str], claimed: str | None, record: str | None
) -> tuple[str, list[str]]:
    """Nobody can take back a sent list. The helpdesk must say yes, too."""
    return decide([*signals, *role_signals_v2(claimed, record)])


# endregion: gates
