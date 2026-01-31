"""Task: S2_FOR_05 — print a 10x10 multiplication table."""


def format_table(size: int = 10) -> list[str]:
    lines: list[str] = []
    for row in range(1, size + 1):
        cells = []
        for col in range(1, size + 1):
            cells.append(f"{row * col:4}")
        lines.append("".join(cells))
    return lines


def main() -> None:
    for line in format_table():
        print(line)


if __name__ == "__main__":
    main()
