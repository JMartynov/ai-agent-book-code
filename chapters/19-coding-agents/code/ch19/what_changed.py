"""The files before and after the work: ``python -m ch19.what_changed``."""

from __future__ import annotations

from ch19.agent import first_try
from ch19.files import BEFORE
from ch19.gates import changed_files


def main() -> None:
    after = first_try()
    for name in sorted(changed_files(BEFORE, after)):
        print(name)
        print(f"  before:  {BEFORE[name]}")
        print(f"  after:   {after[name]}")


if __name__ == "__main__":
    main()
