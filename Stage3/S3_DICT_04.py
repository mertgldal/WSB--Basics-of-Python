"""Task: S3_DICT_04 — omit selected keys."""

from typing import Iterable


def omit(data: dict[str, object], keys: Iterable[str]) -> dict[str, object]:
    ban = set(keys)
    return {key: value for key, value in data.items() if key not in ban}


def main() -> None:
    record = {"id": 1, "password": "secret", "name": "User"}
    print(omit(record, ["password", "token"]))


if __name__ == "__main__":
    main()
