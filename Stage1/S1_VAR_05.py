"""Task: S1_VAR_05 — demonstrate truthiness."""

from S0_SETUP_03 import eq

TEST_VALUES = [0, 1, "", "0", [], [0], {}, None]


def is_truthy(value) -> bool:
    return bool(value)


def main() -> None:
    for value in TEST_VALUES:
        print(f"value={value!r} -> {is_truthy(value)}")

    eq(is_truthy(None), False)


if __name__ == "__main__":
    main()
