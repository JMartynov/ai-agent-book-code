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
    text: str = "Please reset your password on the login page."
    source: str = "KB-38"
    down: bool = False
    meanwhile: Callable[[], None] = nothing
    prompts: list[str] = field(default_factory=list)

    def answer(self, prompt: str) -> str:
        self.prompts.append(prompt)
        self.meanwhile()
        if self.down:
            raise ModelDown
        return json.dumps({"text": self.text, "source": self.source})
