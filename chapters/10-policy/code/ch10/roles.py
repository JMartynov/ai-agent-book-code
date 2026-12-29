"""Who says that the sender is an administrator?"""

from __future__ import annotations


# region: first
def role_signals_v1(role: str | None) -> list[str]:
    """An empty list means: no reason to stop."""
    return [] if role == "administrator" else ["not an administrator"]


# endregion: first


# region: second
def role_signals_v2(claimed: str | None, record: str | None) -> list[str]:
    if record is None:
        return ["role not known"]
    signals = role_signals_v1(record)
    if claimed is not None and claimed != record:
        signals.append("role differs")
    return signals


# endregion: second
