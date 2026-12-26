"""An agent that fails from time to time. The rate is chosen, not measured."""

from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Unsteady:
    failure_rate: float
    dice: random.Random

    def run(self) -> bool:
        """True when the run was good."""
        return self.dice.random() >= self.failure_rate
