"""Task: S1_IF_01 — shipping cost calculator."""

from typing import Optional


def _is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def shipping_cost(weight_kg, is_member: bool) -> Optional[float]:
    if not _is_number(weight_kg) or weight_kg <= 0:
        return None

    if weight_kg <= 1:
        base = 10.0
    elif weight_kg <= 5:
        base = 20.0
    else:
        base = 30.0

    if is_member:
        base *= 0.8
    return base


def main() -> None:
    tests = [
        (0, False),
        (1, False),
        (1, True),
        (5, False),
        (5, True),
        (6, False),
        (6, True),
        ("heavy", True),
    ]
    for weight, is_member in tests:
        result = shipping_cost(weight, is_member)
        print(f"shipping_cost({weight!r}, {is_member}) -> {result}")


if __name__ == "__main__":
    main()
