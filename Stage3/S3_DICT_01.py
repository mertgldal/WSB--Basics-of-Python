"""Task: S3_DICT_01 — safe get by dotted path."""

from typing import Any


def get_path(obj: dict[str, Any], path: str, fallback: Any = None) -> Any:
    current: Any = obj
    for part in path.split("."):
        if not isinstance(current, dict) or part not in current:
            return fallback
        current = current[part]
    return current


def main() -> None:
    data = {"a": {"b": {"c": 123}}}
    print(get_path(data, "a.b.c", "missing"))
    print(get_path(data, "a.b.d", "missing"))
    print(get_path(data, "a.b.c.d", "missing"))
    print(get_path({}, "a", "missing"))


if __name__ == "__main__":
    main()
