"""Task: S3_DICT_05 — invert dictionary handling collisions."""

from collections.abc import Hashable


def invert(data: dict[Hashable, Hashable]) -> dict[Hashable, object]:
    inverted: dict[Hashable, object] = {}
    for key, value in data.items():
        if value in inverted:
            existing = inverted[value]
            if isinstance(existing, list):
                existing.append(key)
            else:
                inverted[value] = [existing, key]
        else:
            inverted[value] = key
    return inverted


def main() -> None:
    data = {"a": 1, "b": 2, "c": 1}
    print(invert(data))


if __name__ == "__main__":
    main()
