"""Task: S3_LAM_04 — sum of squares of even numbers using functional helpers."""

from functools import reduce


def sum_of_even_squares(numbers: list[int]) -> int:
    evens = list(filter(lambda n: n % 2 == 0, numbers))
    squares = list(map(lambda n: n * n, evens))
    total = reduce(lambda acc, n: acc + n, squares, 0)
    print("Evens:", evens)
    print("Squares:", squares)
    return total


def main() -> None:
    data = [1, 2, 3, 4, 5, 6]
    print("Sum:", sum_of_even_squares(data))


if __name__ == "__main__":
    main()
