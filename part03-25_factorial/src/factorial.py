
while True:

    number = int(input("Please type in a number:"))

    count1 = 1
    count2 = 2

    if number <= 0:
        print("Thanks and bye!")
        break

    while count2 <= number:

        count1 = count1 * count2
        count2 = count2 + 1 

    print(f"The factorial of the number {number} is {count1}") 


