"""Two judges with similar agreement, and one agent asked ten times."""

from __future__ import annotations

from ch18.agreement import agreement, bad_found, good_refused, kappa
from ch18.cases import all_cases
from ch18.judges import always_good, careful
from ch18.repeats import RUNS, chance_to_pass


def main() -> None:
    cases = all_cases()
    print("Fifty answers, and two judges")
    print("  judge     agrees   kappa   bad found   good refused")
    for name, judge in (("first", always_good), ("second", careful)):
        found, bad = bad_found(cases, judge)
        refused, good = good_refused(cases, judge)
        percent = f"{agreement(cases, judge):.0%}"
        numbers = (
            f"{kappa(cases, judge):.2f}    {found} of {bad}      {refused} of {good}"
        )
        print(f"  {name:<8}  {percent:<7}  {numbers}")

    print("\nOne agent, and the same ticket again and again")
    for count in (1, 10):
        print(f"  asked {count:>2} times: {sum(RUNS[:count])} of {count} good")

    print("\nAn agent that fails one time in ten")
    for repeats in (1, 3, 10, 30):
        chance = f"{chance_to_pass(0.1, repeats):.0%}"
        print(f"  {repeats:>2} runs in a row are all green in {chance:>3} of the cases")


if __name__ == "__main__":
    main()
