"""The first check: does the connector have the right methods?"""

from __future__ import annotations


# region: shape
def has_all_methods(connector: type) -> bool:
    return all(
        callable(getattr(connector, name, None)) for name in ("add_note", "notes")
    )


# endregion: shape
