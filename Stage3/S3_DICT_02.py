"""Task: S3_DICT_02 — shallow merge defaults with overrides."""

from typing import Any


def merge_defaults(defaults: dict[str, Any], overrides: dict[str, Any]) -> dict[str, Any]:
    return {**defaults, **overrides}


def main() -> None:
    defaults = {"name": "unknown", "flags": {"email": True}}
    overrides = {"name": "Alice"}
    merged = merge_defaults(defaults, overrides)
    print("Merged:", merged)

    overrides2 = {"flags": {"email": False}}
    shallow = merge_defaults(defaults, overrides2)
    print("Shallow replaces nested dict entirely:", shallow)


if __name__ == "__main__":
    main()
