"""Task: S2_FOR_04 — count occurrences using loops."""

from typing import Iterable, TypeVar

T = TypeVar("T")


def count_occurrences(values: Iterable[T]) -> dict[T, int]:
    counts: dict[T, int] = {}
    for item in values:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
    return counts


def main() -> None:
    items = ["a", "b", "a", "c", "b", "a"]
    print(count_occurrences(items))


if __name__ == "__main__":
    main()
