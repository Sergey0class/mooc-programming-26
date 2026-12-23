# Write your solution here

number = int(input("Please type in a number:"))

count1 = 1
count2 = number

if number == 1:
    print("1")
else:

    while count1 < count2:

        print(count1)
        print(count2)
        count1 = count1 + 1
        count2 = count2 - 1

        if count1 == count2:
            print(count1)
            break

