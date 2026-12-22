# Write your solution here


def length_of_longest(list_str: list):

    max_size = len(list_str[0])

    for i in list_str:
        size = len(i)

        if size > max_size:
            max_size = size

    return max_size
