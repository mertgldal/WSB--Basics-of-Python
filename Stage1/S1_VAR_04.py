"""Task: S1_VAR_04 — identity vs equality."""


def main() -> None:
    a = [1, 2, 3]
    b = [1, 2, 3]
    c = a

    print("a == b:", a == b)
    print("a is b:", a is b)
    print("a is c:", a is c)

    name = None
    print("name is None:", name is None)

    text1 = "hello" * 2
    text2 = "hellohello"
    print("text1 == text2:", text1 == text2)
    print("text1 is text2:", text1 is text2)

    # Use is for identity, == for equality.


if __name__ == "__main__":
    main()
