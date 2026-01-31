"""Task: S2_LIST_01 — clean number strings."""

from typing import Iterable


def clean_numbers(values: Iterable[str]) -> list[float]:
    cleaned: list[float] = []
    for raw in values:
        try:
            cleaned.append(float(str(raw).strip()))
        except (ValueError, TypeError):
            continue
    return cleaned


def main() -> None:
    samples = [" 1 ", "x", "2", None, "3.5"]
    print("Input:", samples)
    print("Output:", clean_numbers(samples))


if __name__ == "__main__":
    main()
