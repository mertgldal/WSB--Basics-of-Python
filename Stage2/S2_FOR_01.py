"""Task: S2_FOR_01 — FizzBuzz variant."""


def fizzbuzz(n: int) -> list[str]:
    output: list[str] = []
    for number in range(1, n + 1):
        entry = ""
        if number % 3 == 0:
            entry += "Fizz"
        if number % 5 == 0:
            entry += "Buzz"
        output.append(entry or str(number))
    return output


def main() -> None:
    for item in fizzbuzz(30):
        print(item)


if __name__ == "__main__":
    main()
