# Write your solution here

my_list = []
value = 0

while True:

    print(f"The list is now {my_list}")

    command = input("a(d)d, (r)emove or e(x)it: ")

    if command == "d":
        value+=1
        my_list.append(value)
    elif command == "r":
        my_list.pop()
        value-=1
    elif command == "x":
        print("Bye!")
        break