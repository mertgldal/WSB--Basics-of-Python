"""Task: S3_LAM_06 — transform dictionary values with lambda."""

from typing import Callable, TypeVar

K = TypeVar("K")
V = TypeVar("V")
R = TypeVar("R")


def map_values(data: dict[K, V], fn: Callable[[V], R]) -> dict[K, R]:
    return {key: fn(value) for key, value in data.items()}


def main() -> None:
    prices = {"apple": 1.0, "orange": 1.5}
    print(map_values(prices, lambda price: price * 1.2))


if __name__ == "__main__":
    main()
