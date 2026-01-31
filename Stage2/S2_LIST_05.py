"""Task: S2_LIST_05 — compute basic statistics."""

from typing import Iterable


def stats(numbers: Iterable[float]) -> dict[str, float] | None:
    nums = list(numbers)
    if not nums:
        return None
    total = sum(nums)
    return {
        "min": min(nums),
        "max": max(nums),
        "avg": total / len(nums),
        "sum": total,
    }


def main() -> None:
    samples = [[1, 2, 3], [-5, 0, 5, 10], []]
    for sample in samples:
        print(f"stats({sample}) -> {stats(sample)}")


if __name__ == "__main__":
    main()
