"""Task: S1_VAR_09 — demonstrate type hints are not enforced."""


def add(a: int, b: int) -> int:
    return a + b


def main() -> None:
    print("add(2, 3) ->", add(2, 3))
    print("add('a', 'b') ->", add("a", "b"))
    # Type hints are for tooling/readability, not automatic runtime checks.


if __name__ == "__main__":
    main()
