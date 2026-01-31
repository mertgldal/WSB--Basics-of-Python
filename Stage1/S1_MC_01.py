"""Task: S1_MC_01 — map weekday numbers to names using match/case."""


def day_name(n: int):
    match n:
        case 1:
            return "Monday"
        case 2:
            return "Tuesday"
        case 3:
            return "Wednesday"
        case 4:
            return "Thursday"
        case 5:
            return "Friday"
        case 6:
            return "Saturday"
        case 7:
            return "Sunday"
        case _:
            return None


def main() -> None:
    for value in range(0, 9):
        print(f"day_name({value}) -> {day_name(value)!r}")


if __name__ == "__main__":
    main()
