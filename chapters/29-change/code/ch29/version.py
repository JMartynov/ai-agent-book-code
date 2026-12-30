"""One name for everything that can change the behaviour of the agent."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping

# region: version
PARTS = {
    "code, connectors, packages",
    "prompt",
    "model",
    "model settings",
    "tools and their texts",
    "rules and limits",
    "checks at run time",
    "articles",
    "search settings",
    "form of saved states",
}


def version_name(parts: Mapping[str, str]) -> str:
    if set(parts) != PARTS:
        raise ValueError(f"missing or unknown: {sorted(set(parts) ^ PARTS)}")
    content = json.dumps(parts, sort_keys=True)
    return hashlib.sha256(content.encode()).hexdigest()[:12]


# endregion: version
