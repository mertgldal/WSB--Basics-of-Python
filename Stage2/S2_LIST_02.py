"""Task: S2_LIST_02 — deduplicate without using set."""

from typing import Iterable, TypeVar

T = TypeVar("T")


def unique(values: Iterable[T]) -> list[T]:
    seen: list[T] = []
    result: list[T] = []
    for item in values:
        if item in seen:
            continue
        seen.append(item)
        result.append(item)
    return result


def main() -> None:
    items = [1, 2, 2, 3, 1, 4, 4]
    print("Input:", items)
    print("Unique:", unique(items))


if __name__ == "__main__":
    main()
