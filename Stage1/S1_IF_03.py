"""Task: S1_IF_03 — normalize user names."""


def normalize_name(value) -> str:
    if not value:
        return "Anonymous"
    name = str(value).strip()
    return name if name else "Anonymous"


def main() -> None:
    for value in ["", " ", None, " Ola ", "Alex"]:
        print(f"normalize_name({value!r}) -> {normalize_name(value)!r}")


if __name__ == "__main__":
    main()
