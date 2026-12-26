"""Who says that the sender is an administrator?"""

from __future__ import annotations


# region: roles
def role_signals_v1(reported: str) -> list[str]:
    return [] if reported == "administrator" else ["not an administrator"]


def role_signals_v2(reported: str | None, record: str | None) -> list[str]:
    if record is None:
        return ["role not known"]
    if reported is not None and reported != record:
        return ["role differs"]
    return role_signals_v1(record)


# endregion: roles
