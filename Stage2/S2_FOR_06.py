"""Task: S2_FOR_06 — sum values in a matrix."""

from typing import Iterable


def sum_nested(matrix: Iterable[Iterable[float]]):
    total = 0.0
    for row in matrix:
        if not isinstance(row, list):
            return None
        for value in row:
            total += value
    return total


def main() -> None:
    matrices = [
        [[1, 2], [3, 4]],
        [[-1, 1], [2, -2]],
        [1, 2, 3],
    ]
    for matrix in matrices:
        print(f"sum_nested({matrix}) -> {sum_nested(matrix)!r}")


if __name__ == "__main__":
    main()
