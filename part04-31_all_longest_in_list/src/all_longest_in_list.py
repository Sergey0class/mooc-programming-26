# Write your solution here


def all_the_longest(list_str: list):

    long_word_size = 0
    long_list = []

    for i in list_str:
        size = len(i)

        if size > long_word_size:
            long_word_size = size
            long_list = [i]

        elif size == long_word_size:
            long_list.append(i)

    return long_list
