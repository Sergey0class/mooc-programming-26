# Write your solution here


def most_common_character(text: str) -> str:

    char_common = text[0]
    count = text.count(char_common)
    lens = len(text)

    for i in range(1, lens):
        check = text.count(text[i])

        if check > count:
            count = check
            char_common = text[i]

    return char_common
