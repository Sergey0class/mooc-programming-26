# Write your solution here

string = input("Please type in a string:")

count = len(string)

while count >= 0:

    print(string[count:])
    count-=1