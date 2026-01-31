"""Task: S3_PIPE_01 — build a left-to-right function pipeline."""

from typing import Callable, TypeVar

T = TypeVar("T")


def pipe(*fns: Callable[[T], T]) -> Callable[[T], T]:
    def runner(value: T) -> T:
        result = value
        for fn in fns:
            result = fn(result)
        return result

    return runner


def main() -> None:
    add_one = lambda x: x + 1
    double = lambda x: x * 2
    pipeline = pipe(add_one, double, add_one)
    print("pipe result:", pipeline(3))


if __name__ == "__main__":
    main()
