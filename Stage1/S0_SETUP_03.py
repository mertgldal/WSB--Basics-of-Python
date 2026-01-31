"""Task: S0_SETUP_03 — minimal assertion helper."""


def eq(actual, expected) -> None:
    """Raise an AssertionError when the values disagree."""

    if actual != expected:
        raise AssertionError(f"Expected {expected!r}, got {actual!r}")


def _demo() -> None:
    eq(2 + 2, 4)
    print("Helper eq() passed its demo check.")


if __name__ == "__main__":
    _demo()
