"""The first check: is every record complete? It never looks at a change."""

from __future__ import annotations

from ch02.records import Record


def problems(records: list[Record]) -> list[str]:
    return [
        f"{r.id}: a field is empty"
        for r in records
        if not (r.title and r.status and r.owner and r.why)
        or not (r.rejected and r.price and r.reopen_when)
    ]
