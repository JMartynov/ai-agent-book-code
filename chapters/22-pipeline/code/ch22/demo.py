"""Shows two verdicts for the same results, and what a pipeline can hide."""

from __future__ import annotations

from .gate import first, second
from .results import TEN
from .version import same
from .workflow import Step, Workflow, problems, weaker

EXPECTED = (
    "rules",
    "tools",
    "limits",
    "retry",
    "one note",
    "masking",
    "search",
    "linux only",
    "whole ticket",
    "bad network",
)
MAY_SKIP = {"linux only": "needs Linux"}
CAREFUL = "actions/checkout@" + "3d3c42e5aac5ba805825da76410c181273ba90b1"
BEFORE = Workflow(
    (Step("get the code", CAREFUL),), required=frozenset({"rules", "retry"})
)
AFTER = Workflow(
    (
        Step("get the code", "actions/checkout@v7", keys=frozenset({"HELPDESK_KEY"})),
        Step("greet", run="echo ${{ github.event.pull_request.title }}"),
        Step("test", run="pytest", keys=frozenset({"HELPDESK_KEY"})),
    ),
    rights="write",
    required=frozenset({"rules"}),
)
PARTS = ("code", "prompt", "model")
TESTED = {"code": "a1", "prompt": "p1", "model": "model-1"}


def main() -> None:
    states = [result.state for result in TEN]
    passed, skipped = states.count("passed"), states.count("skipped")
    print(f"{len(TEN)} results: {passed} passed, {skipped} skipped")
    print(f"  first gate   {first(TEN)}")
    print(f"  second gate  {second(TEN, EXPECTED, MAY_SKIP)}")

    print("\nA change of the pipeline itself:")
    for problem in problems(AFTER):
        print(f"  {problem}")
    print(f"  no longer required: {', '.join(weaker(BEFORE, AFTER))}")

    changed = TESTED | {"prompt": "p2"}
    unknown = {"code": "a1", "model": "model-1"}
    print("\nIs this the version that was tested?")
    print(f"  the prompt is another one    {same(PARTS, TESTED, changed)}")
    print(f"  nobody recorded the prompt   {same(PARTS, TESTED, unknown)}")


if __name__ == "__main__":
    main()
