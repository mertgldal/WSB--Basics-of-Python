"""Task: S1_VAR_07 — working with NaN."""

import math


def make_nan_via_zero_division() -> float:
    try:
        return 0.0 / 0.0
    except ZeroDivisionError:
        return float("nan")


def main() -> None:
    nan1 = float("nan")
    nan2 = make_nan_via_zero_division()

    print("nan1 == nan1:", nan1 == nan1)
    print("nan1 == nan2:", nan1 == nan2)
    print("math.isnan(nan1):", math.isnan(nan1))
    print("math.isnan(nan2):", math.isnan(nan2))


if __name__ == "__main__":
    main()
