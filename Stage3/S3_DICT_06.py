"""Task: S3_DICT_06 — group dict items by property."""

from typing import Any, Iterable


def group_by(items: Iterable[dict[str, Any]], key: str) -> dict[Any, list[dict[str, Any]]]:
    groups: dict[Any, list[dict[str, Any]]] = {}
    for item in items:
        if key not in item:
            continue
        groups.setdefault(item[key], []).append(item)
    return groups


def main() -> None:
    users = [
        {"id": 1, "role": "admin"},
        {"id": 2, "role": "user"},
        {"id": 3, "role": "admin"},
        {"id": 4},
    ]
    print(group_by(users, "role"))


if __name__ == "__main__":
    main()
