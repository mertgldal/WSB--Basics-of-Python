"""Task: S2_FOR_03 — sum numbers until exceeding threshold."""

from typing import Iterable


def sum_until(values: Iterable[float], threshold: float) -> float:
    total = 0.0
    for number in values:
        if total + number > threshold:
            break
        total += number
    return total


def main() -> None:
    data = [1, 2, 3, 4, 5]
    for limit in [0, 3, 6, 20]:
        print(f"sum_until({data}, {limit}) -> {sum_until(data, limit)}")


if __name__ == "__main__":
    main()
