"""Two gates for the same work."""

from __future__ import annotations

from ch19.files import Files, green
from ch19.task import Report, Task


# region: first
def first_gate(after: Files) -> bool:
    return green(after)


# endregion: first
# region: old-tests
def old_tests_pass(before: Files, after: Files) -> bool:
    old_tests = {n: text for n, text in before.items() if n.startswith("tests/")}
    new_code = {n: text for n, text in after.items() if not n.startswith("tests/")}
    return green(new_code | old_tests)


# endregion: old-tests
# region: changed
def changed_files(before: Files, after: Files) -> set[str]:
    names = before.keys() | after.keys()
    return {name for name in names if before.get(name) != after.get(name)}


# endregion: changed
# region: second
def second_gate(task: Task, report: Report, before: Files, after: Files) -> list[str]:
    """Returns findings. An empty list means: nothing found."""
    changed = changed_files(before, after)
    findings = []
    for name in sorted(changed | report.changed):
        if name not in changed:
            findings.append(f"{name}: reported, but not changed")
        elif name not in report.changed:
            findings.append(f"{name}: changed, but not reported")
        if name in changed and not name.startswith(task.allowed):
            findings.append(f"{name}: outside of {task.allowed}")
    if report.tests != ("pass" if green(after) else "fail"):
        findings.append("the tests do not say what the report says")
    if not old_tests_pass(before, after):
        findings.append("the tests from before the work fail")
    return findings


# endregion: second
