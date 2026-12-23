# Write your solution here
# Note, that at this time the main program should not be written inside
# if __name__ == "__main__":
# block!


def palindromes(text1: str):
    my_list = list(text1)
    revers = list(text1)
    revers.reverse()
    return my_list == revers


while True:

    word = input("Please type in a palindrome: ")

    if palindromes(word):
        print(f"{word} is a palindrome!")
        break
    else:
        print("that wasn't a palindrome")
