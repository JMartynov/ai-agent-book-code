"""A script that plays the model. It proves nothing about a real one."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass, field


class ModelDown(Exception):
    """The service of the model does not answer."""


def nothing() -> None:
    """Nothing happens while the model works."""


@dataclass
class ScriptedModel:
    source: str = "KB-1"
    down: bool = False
    meanwhile: Callable[[], None] = nothing
    prompts: list[str] = field(default_factory=list)

    def answer(self, prompt: str) -> str:
        self.prompts.append(prompt)
        self.meanwhile()
        if self.down:
            raise ModelDown
        text = "Please reset the password."
        return json.dumps({"text": text, "source": self.source})
