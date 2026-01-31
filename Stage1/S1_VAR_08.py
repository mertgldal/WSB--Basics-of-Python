"""Task: S1_VAR_08 — big integers and float precision."""


def main() -> None:
    big_int = 10 ** 100
    big_float = float(big_int)

    print("big_int type:", type(big_int).__name__)
    print("big_int digits:", len(str(big_int)))
    print("big_float type:", type(big_float).__name__)
    print("big_float representation:", big_float)
    print("Floats cannot represent all integer digits exactly at this size.")


if __name__ == "__main__":
    main()
