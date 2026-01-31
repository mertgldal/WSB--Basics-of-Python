"""Task: S2_LIST_06 — transform user records."""

from typing import Iterable


def active_user_names(users: Iterable[dict[str, object]]) -> list[str]:
    return sorted(
        [user["name"].upper() for user in users if user.get("active") and "name" in user],
    )


def main() -> None:
    users = [
        {"id": 1, "name": "alice", "active": True},
        {"id": 2, "name": "Bob", "active": False},
        {"id": 3, "name": "carol", "active": True},
        {"id": 4, "active": True},
    ]
    print(active_user_names(users))


if __name__ == "__main__":
    main()
