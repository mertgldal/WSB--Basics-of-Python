"""Task: S2_LIST_04 — flatten one nesting level."""

from typing import Iterable, TypeVar

T = TypeVar("T")


def flatten1(values: Iterable[object]) -> list[object]:
    flattened: list[object] = []
    for item in values:
        if isinstance(item, list):
            flattened.extend(item)
        else:
            flattened.append(item)
    return flattened


def main() -> None:
    data = [1, [2, 3], 4, [5, 6], [[7, 8]]]
    print("Input:", data)
    print("Flattened:", flatten1(data))


if __name__ == "__main__":
    main()
