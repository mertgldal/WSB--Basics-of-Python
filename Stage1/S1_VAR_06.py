"""Task: S1_VAR_06 — safe integer conversion helper."""

TEST_VALUES = ["12", " 12 ", "12x", "", None]


def to_int_or_none(value):
    if value is None:
        return None
    try:
        return int(str(value).strip())
    except (ValueError, TypeError):
        return None


def main() -> None:
    for value in TEST_VALUES:
        print(f"to_int_or_none({value!r}) -> {to_int_or_none(value)!r}")


if __name__ == "__main__":
    main()
