"""The switch for the model. What nobody can read means "off"."""

from __future__ import annotations

import json
from pathlib import Path


# region: switch
def ai_enabled(path: Path) -> bool:
    try:
        settings = json.loads(path.read_text(encoding="utf-8"))
        return settings["ai_enabled"] is True
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        return False


# endregion: switch
