number = int(input("Please type in a number: "))

mul1 = 1

while mul1 <= number:

    mul2 = 1

    while mul2 <= number:

        print(f"{mul1} x {mul2} = {mul1 * mul2}") 
        mul2 = mul2 + 1

    mul1 = mul1 + 1