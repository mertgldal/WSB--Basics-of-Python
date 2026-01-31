"""Task: S1_VAR_01 — catalog of values and their runtime types."""

from pprint import pprint


def catalog() -> list[dict[str, object]]:
    def sample_function() -> str:
        return "hello"

    values = {
        "integer": 42,
        "floating": 3.1415,
        "text": "Python",
        "boolean": True,
        "nothing": None,
        "list": [1, 2, 3],
        "tuple": (1, 2, 3),
        "dict": {"a": 1, "b": 2},
        "set": {1, 2, 3},
        "function": sample_function,
    }
    return [
        {
            "name": name,
            "value": value,
            "type": type(value),
            "type_name": type(value).__name__,
        }
        for name, value in values.items()
    ]


def main() -> None:
    pprint(catalog())


if __name__ == "__main__":
    main()
