"""Task: S1_MC_03 — simple calculator using match/case."""

from typing import Optional


def _is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def calc(a, op: str, b) -> Optional[float]:
    if not (_is_number(a) and _is_number(b)):
        return None

    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return None if b == 0 else a / b
        case _:
            return None


def main() -> None:
    tests = [
        (10, "+", 5),
        (10, "-", 5),
        (10, "*", 5),
        (10, "/", 2),
        (10, "/", 0),
        ("10", "+", 5),
        (10, "%", 5),
    ]
    for a, op, b in tests:
        print(f"calc({a!r}, {op!r}, {b!r}) -> {calc(a, op, b)!r}")


if __name__ == "__main__":
    main()
