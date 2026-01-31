"""Task: S3_LAM_03 — closure factory returning lambdas."""

from typing import Callable


def make_adder(x: int) -> Callable[[int], int]:
    return lambda y: x + y


def main() -> None:
    add10 = make_adder(10)
    add3 = make_adder(3)
    for value in [0, 5, -2]:
        print(f"add10({value}) -> {add10(value)}")
    for value in [0, 5, -2]:
        print(f"add3({value}) -> {add3(value)}")


if __name__ == "__main__":
    main()
