"""Task: S1_VAR_10 — mini inspector utility."""

from collections.abc import Iterable
from pprint import pprint


VALUES = [
    0,
    1,
    -1,
    0.0,
    "text",
    "",
    [],
    [1, 2],
    {"a": 1},
    None,
    lambda x: x * 2,
]


def inspect(value) -> dict[str, object]:
    is_callable = callable(value)
    is_iterable = False
    if not isinstance(value, (str, bytes)):
        try:
            iter(value)
        except TypeError:
            is_iterable = False
        else:
            is_iterable = True
    else:
        is_iterable = True

    return {
        "value": value,
        "type_name": type(value).__name__,
        "is_none": value is None,
        "is_callable": is_callable,
        "is_iterable": is_iterable,
        "truthy": bool(value),
    }


def main() -> None:
    pprint([inspect(value) for value in VALUES])


if __name__ == "__main__":
    main()
