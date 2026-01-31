"""Task: S2_LIST_03 — chunk a list."""

from typing import Iterable, TypeVar

T = TypeVar("T")


def chunk(values: Iterable[T], size: int) -> list[list[T]] | None:
    if size <= 0:
        return None
    result: list[list[T]] = []
    current: list[T] = []
    for item in values:
        current.append(item)
        if len(current) == size:
            result.append(current)
            current = []
    if current:
        result.append(current)
    return result


def main() -> None:
    items = list(range(1, 11))
    print("Chunks of size 3:", chunk(items, 3))
    print("Chunks of size 0:", chunk(items, 0))


if __name__ == "__main__":
    main()
