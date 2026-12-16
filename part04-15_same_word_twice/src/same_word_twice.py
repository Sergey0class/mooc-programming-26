# Write your solution here

my_list = []
no_twice = 0

while True:

    word = input("Word: ")

    if  word in my_list:
        break
    else:
        my_list.append(word)
        no_twice+=1

print(f"You typed in {no_twice} different words")