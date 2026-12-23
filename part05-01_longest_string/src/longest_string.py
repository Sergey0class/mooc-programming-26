# Write your solution here


def longest(strings: list) -> str:
    max_string = strings[0]

    for i in range(1, len(strings)):
        size = len(strings[i])
        size_old = len(max_string)

        if size > size_old:
            max_string = strings[i]

    return max_string
