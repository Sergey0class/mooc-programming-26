# Write your solution here


def shortest(list_str: list):

    short_word_size = len(list_str[0])
    short_word = list_str[0]

    for i in list_str:
        size = len(i)

        if size < short_word_size:
            short_word_size = size
            short_word = i

    return short_word
