"""Task: S1_VAR_03 — mutability difference between list and tuple."""


def main() -> None:
    lst = [1, 2, 3]
    lst[1] = 99
    print("List modified:", lst)

    tup = (1, 2, 3)
    try:
        tup[1] = 99
    except TypeError as exc:
        print("Tuple modification failed:", exc)

    print("Lists allow item assignment, tuples preserve their contents once created.")


if __name__ == "__main__":
    main()
