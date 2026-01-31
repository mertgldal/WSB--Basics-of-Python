"""Task: S3_LAM_02 — sort by key using lambda."""

from pprint import pprint


def main() -> None:
    people = [
        {"name": "Charlie", "age": 35},
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": 25},
    ]
    print("Before:")
    pprint(people)

    sorted_people = sorted(people, key=lambda person: person["age"])
    print("After:")
    pprint(sorted_people)


if __name__ == "__main__":
    main()
