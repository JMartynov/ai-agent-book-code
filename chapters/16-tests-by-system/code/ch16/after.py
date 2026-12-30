"""The same rule meets tests that can see its failure: ``python -m ch16.after``."""

from __future__ import annotations

from ch16.always import show
from ch16.before import TICKET
from ch16.fitting_tests import damage, difference, leak, random_texts
from ch16.rule import mask, new_mask, old_mask


def main() -> None:
    texts = random_texts(2_000, seed=16)
    print("Thursday, Kim's rule:")
    print(
        f"  old and new differ for:     {show(difference(old_mask, new_mask, texts))}"
    )
    print(f"  a number stays visible in:  {show(leak(new_mask, texts))}")
    print("The repaired rule:")
    print(f"  a number stays visible in:  {show(leak(mask, texts))}")
    print(f"  something else is lost in:  {show(damage(mask, texts))}")
    print("The ticket on Monday:")
    print(f"  the customer writes: {TICKET}")
    print(f"  the model reads:     {mask(TICKET)}")


if __name__ == "__main__":
    main()
