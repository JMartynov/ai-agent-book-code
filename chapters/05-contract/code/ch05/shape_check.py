"""What an interface can check: does the connector have the right methods?"""

from __future__ import annotations


# region: shape
def has_all_methods(connector: object) -> bool:
    return all(
        callable(getattr(connector, name, None))
        for name in ("add_internal_note", "has_note")
    )


# endregion: shape
