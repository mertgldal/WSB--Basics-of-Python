"""Task: S3_DICT_03 — select only requested keys."""

from typing import Iterable


def pick(data: dict[str, object], keys: Iterable[str]) -> dict[str, object]:
    return {key: data[key] for key in keys if key in data}


def main() -> None:
    person = {"name": "Bob", "age": 30, "city": "Paris"}
    print(pick(person, ["name", "city", "country"]))


if __name__ == "__main__":
    main()
