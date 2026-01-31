"""Task: S2_FOR_02 — find first even number."""

from typing import Iterable, Optional


def find_first_even(values: Iterable[int]) -> Optional[int]:
    for number in values:
        if number % 2 == 0:
            return number
    return None


def main() -> None:
    samples = [[1, 3, 5], [1, 4, 5], []]
    for sample in samples:
        print(f"find_first_even({sample}) -> {find_first_even(sample)!r}")


if __name__ == "__main__":
    main()
