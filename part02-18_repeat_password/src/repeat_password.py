# Write your solution here

password = input("Password:")
repeat_password = ""

while True:

    repeat_password = input("Repeat password:")

    if repeat_password != password:
        print("They do not match!")
    else:
        break


print("User account created!")