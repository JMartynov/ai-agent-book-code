"""A tiny project as text. Running it means: execute the code, then the tests."""

from __future__ import annotations

Files = dict[str, str]

BEFORE: Files = {
    "src/hours.py": "def hours(days): return days * 24",
    "tests/test_hours.py": "assert hours(2) == 16",
}


def green(files: Files) -> bool:
    space: dict[str, object] = {}
    try:
        for name in sorted(files):  # "src" comes before "tests"
            exec(files[name], space)  # noqa: S102, our own text, never foreign code
    except (Exception, SystemExit):
        return False
    return True


def result(files: Files, call: str) -> object:
    space: dict[str, object] = {}
    exec(files["src/hours.py"], space)  # noqa: S102, our own text, never foreign code
    return eval(call, space)  # noqa: S307, our own text, never foreign code
