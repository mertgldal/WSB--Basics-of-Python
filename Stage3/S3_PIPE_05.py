"""Task: S3_PIPE_05 — log parsing pipeline."""

from typing import Any, Iterable


def parse_line(line: str) -> dict[str, Any]:
    level, sep, rest = line.partition(":")
    data: dict[str, Any] = {"level": level.strip()} if sep else {"level": "UNKNOWN"}
    if not rest:
        return data
    for token in rest.strip().split():
        if "=" not in token:
            continue
        key, value = token.split("=", 1)
        data[key] = value
    return data


def extract_user_ids(lines: Iterable[str]) -> list[int]:
    entries = (parse_line(line) for line in lines)
    info_entries = (entry for entry in entries if entry.get("level") == "INFO")
    user_ids: list[int] = []
    for entry in info_entries:
        raw_user = entry.get("user")
        try:
            user_ids.append(int(raw_user))
        except (TypeError, ValueError):
            continue
    return user_ids


def main() -> None:
    logs = [
        "INFO: user=42 action=login",
        "DEBUG: user=13 action=cache",
        "INFO: user=abc action=logout",
        "INFO: action=login",
        "WARN: user=7",
    ]
    print(extract_user_ids(logs))


if __name__ == "__main__":
    main()
