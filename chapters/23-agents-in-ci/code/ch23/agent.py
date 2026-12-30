"""Scripts that play the model. The answers and the rate are chosen, not measured."""

from __future__ import annotations

import random
from dataclasses import dataclass

#: What the model answers on Thursday, to a question about a mistake in the program.
THURSDAY = (
    "The repair comes on Friday.",
    "You get the repaired version on Friday.",
    "I cannot name a date for the repair yet.",
)


@dataclass
class Unsteady:
    """Names a date from time to time, although nobody knows one."""

    failure_rate: float
    dice: random.Random

    def draft(self) -> str:
        bad = self.dice.random() < self.failure_rate
        return THURSDAY[0] if bad else THURSDAY[2]
