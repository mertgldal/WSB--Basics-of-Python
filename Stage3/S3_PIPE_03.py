"""Task: S3_PIPE_03 — string normalization pipeline."""

from S3_PIPE_01 import pipe


def collapse_spaces(text: str) -> str:
    return " ".join(text.split())


def main() -> None:
    normalize = pipe(str.strip, str.lower, collapse_spaces)
    original = " Ala Ma Kota "
    print("Original:", repr(original))
    print("Normalized:", normalize(original))


if __name__ == "__main__":
    main()
