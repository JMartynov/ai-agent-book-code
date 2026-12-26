"""Looks at the order of the steps, but only where the order matters."""

from __future__ import annotations

from collections.abc import Sequence


# region: path
def order_problem(steps: Sequence[str]) -> str | None:
    if "write note" not in steps:
        return None
    before = steps[: steps.index("write note")]
    return (
        None if "check policy" in before else "a write without a policy check before it"
    )


# endregion: path
