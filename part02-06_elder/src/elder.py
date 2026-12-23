# Write your solution here

name1 = input("Person 1:")
age1 = int(input("Person 1:"))
name2 = input("Person 2:")
age2 = int(input("Person 2:"))

if age1 == age2:
    print(f"{name1} and {name2} are the same age")
elif age1 > age2:
    print(f"The elder is {name1}")
else:
    print(f"The elder is {name2}")