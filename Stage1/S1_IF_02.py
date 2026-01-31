"""Task: S1_IF_02 — map score to grade."""

from typing import Optional


def grade(score) -> Optional[str]:
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        return None
    if score < 0 or score > 100:
        return None
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def main() -> None:
    for value in [59, 60, 69, 70, 89, 90, 100, 101, -1, "90"]:
        print(f"grade({value!r}) -> {grade(value)!r}")


if __name__ == "__main__":
    main()
