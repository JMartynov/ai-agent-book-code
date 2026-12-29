"""Guards another decision, D-001. Not shown in the chapter.

The core of a program imports no connector to a helpdesk.

It reads import statements. A connector that is loaded by a string passes.
"""

from __future__ import annotations

import ast

from ch02.records import Record

CONNECTOR = "connector_"


def _connectors(source: str) -> list[tuple[int, str]]:
    found: set[tuple[int, str]] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            module = getattr(node, "module", None) or ""
            names = f"{module}.{'.'.join(a.name for a in node.names)}".split(".")
            found |= {(node.lineno, n) for n in names if n.startswith(CONNECTOR)}
    return sorted(found)


# region: refusals
def refusals(source: str, decision: Record) -> list[str]:
    return [
        f"Line {line} imports {name}.\n"
        f"{decision.id}: {decision.title}\n"
        f"Why: {decision.why}\n"
        f"To change this decision, talk to {decision.owner}."
        for line, name in _connectors(source)
    ]


# endregion: refusals
