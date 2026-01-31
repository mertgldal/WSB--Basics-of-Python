"""Task: S3_PIPE_04 — streaming numeric pipeline."""

from typing import Iterable, Iterator


def strip_all(values: Iterable[str]) -> Iterator[str]:
    for value in values:
        yield value.strip()


def to_floats(values: Iterable[str]) -> Iterator[float]:
    for value in values:
        if not value:
            continue
        try:
            yield float(value)
        except ValueError:
            continue


def double_all(values: Iterable[float]) -> Iterator[float]:
    for value in values:
        yield value * 2


def main() -> None:
    raw = [" 1 ", "abc", "2", "", "3.5"]
    pipeline = double_all(to_floats(strip_all(raw)))
    total = sum(pipeline)
    print("Total:", total)


if __name__ == "__main__":
    main()
