
number = int(input("Please type in a number:"))

count1 = 2
count2 = 1

while True:

    if number == 1:
        print("1")
        break

    print(count1)
    print(count2)
    count1 = count1 + 2
    count2 = count2 + 2

    if count1 > number:
        if number % 2 != 0:
            print(count2)
        break
