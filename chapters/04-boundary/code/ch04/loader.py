"""Finds the connector that the settings name. Not shown in the chapter."""

from __future__ import annotations

from collections.abc import Callable, Mapping

from ch04.interface import Desk

Settings = Mapping[str, object]


# region: load
def load(
    name: str, installed: Mapping[str, Callable[[Settings], Desk]], settings: Settings
) -> Desk:
    if not name:
        raise ValueError("No helpdesk is configured.")
    if name not in installed:
        known = ", ".join(sorted(installed))
        raise ValueError(f"{name!r} is not installed. Installed: {known}.")
    return installed[name](settings)


# endregion: load
