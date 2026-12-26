"""Two connectors, two kinds of check: ``python -m ch05.demo``."""

from __future__ import annotations

from ch05.careless_desk import CarelessDesk
from ch05.good_desk import GoodDesk
from ch05.shape_check import has_all_methods
from ch05.suite import accepted, run


def main() -> None:
    print("First check: are all methods there?")
    for connector in (GoodDesk, CarelessDesk):
        print(
            f"  {connector.__name__}: {'yes' if has_all_methods(connector) else 'NO'}"
        )

    print("Second check: are the promises kept?")
    for connector in (GoodDesk, CarelessDesk):
        results = run(connector)
        print(f"  {connector.__name__}: {'yes' if accepted(results) else 'NO'}")
        for check, result in results.items():
            if result != "kept":
                print(f"    {check.replace('_', ' ')}:")
                print(f"      {result}")


if __name__ == "__main__":
    main()
