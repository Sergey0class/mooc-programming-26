# Write your solution here


def no_vowels(text: str) -> str:

    result = ""
    list = ["a", "e", "i", "o", "u"]

    for i in range(0, len(text)):
        char = text[i]

        if char not in list:
            result += char

    return result
