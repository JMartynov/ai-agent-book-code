"""What the model reads about its tools, and the one door for its calls."""

from __future__ import annotations

import inspect
from collections.abc import Callable, Mapping


def arguments_of(tool: Callable[..., str]) -> list[str]:
    return list(inspect.signature(tool).parameters)


def described(tools: Mapping[str, Callable[..., str]]) -> list[str]:
    """One line for each tool. A real interface also tells the model the types."""
    return [
        f"{name}({', '.join(arguments_of(tool))}): {inspect.getdoc(tool)}"
        for name, tool in tools.items()
    ]


# region: call
def call(
    tools: Mapping[str, Callable[..., str]], name: str, given: Mapping[str, object]
) -> str:
    if name not in tools:
        return f"ERROR: no tool {name!r}. You have: {', '.join(tools)}."
    tool = tools[name]
    accepted = arguments_of(tool)
    if set(given) != set(accepted):
        return f"ERROR: {name} needs exactly: {', '.join(accepted)}."
    if not all(isinstance(value, str) for value in given.values()):
        return f"ERROR: {name} needs a text for: {', '.join(accepted)}."
    return tool(**given)


# endregion: call
