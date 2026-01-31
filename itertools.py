from itertools import groupby

data = ["apple", "apricot", "banana", "blueberry", "cherry"]

groups = {
    key: list(group)
    for key, group in groupby(sorted(data), key=lambda x: x[0])
}

print(groups)