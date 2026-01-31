"""Task: S1_VAR_02 — demonstrate rebinding and dynamic typing."""


def main() -> None:
    x = 10
    print(x, type(x).__name__)

    x = 2.5
    print(x, type(x).__name__)

    x = "data"
    print(x, type(x).__name__)

    x = [1, 2, 3]
    print(x, type(x).__name__)

    # Dynamic typing lets a single variable name refer to values of any type at runtime.


if __name__ == "__main__":
    main()
