word = input("Please type in a sentence: ")

count = 0
index = 0

while count < len(word):

    print(word[count])

    while word[count] != " ":

        count = count + 1

        if count == len(word):
            break

    count = count + 1
