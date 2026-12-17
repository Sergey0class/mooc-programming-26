# Write your solution here

my_list = []

while True:

    word = int(input("New item: "))

    if word == 0:
        print("Bye!")
        break

    my_list.append(word)

    print(f"The list now: {my_list}")
    print(f"The list in order: {sorted(my_list)}")
