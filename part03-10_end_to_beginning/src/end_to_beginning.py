
input_string = input("Please type in a string:")
count = 1

while count <= len(input_string):
    print(input_string[len(input_string) - count])
    count = count + 1 