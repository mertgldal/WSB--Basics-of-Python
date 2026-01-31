"""Task: S3_LAM_05 — higher-order predicate factory."""

from typing import Callable


def at_least(min_value: int) -> Callable[[int], bool]:
    return lambda value: value >= min_value


def main() -> None:
    data = [1, 5, 10, 15]
    filtered = list(filter(at_least(10), data))
    print(filtered)


if __name__ == "__main__":
    main()
