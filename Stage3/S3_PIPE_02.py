"""Task: S3_PIPE_02 — build a right-to-left function composer."""

from typing import Callable, TypeVar

from S3_PIPE_01 import pipe

T = TypeVar("T")


def compose(*fns: Callable[[T], T]) -> Callable[[T], T]:
    def runner(value: T) -> T:
        result = value
        for fn in reversed(fns):
            result = fn(result)
        return result

    return runner


def main() -> None:
    add_one = lambda x: x + 1
    double = lambda x: x * 2

    via_pipe = pipe(add_one, double)
    via_compose = compose(add_one, double)

    print("pipe(add_one, double)(3) ->", via_pipe(3))
    print("compose(add_one, double)(3) ->", via_compose(3))


if __name__ == "__main__":
    main()
