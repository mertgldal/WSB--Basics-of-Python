"""Task: S3_LAM_01 — define simple lambdas."""

square = lambda n: n * n
is_odd = lambda n: n % 2 == 1
greet = lambda name: f"Hello, {name}!"


def main() -> None:
    print([square(n) for n in [0, 1, 5]])
    print([is_odd(n) for n in [0, 1, 2]])
    print([greet(name) for name in ["Ada", "Bob", "Cara"]])


if __name__ == "__main__":
    main()
