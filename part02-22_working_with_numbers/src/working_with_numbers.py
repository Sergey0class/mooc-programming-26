# Write your solution here


sum= 0
count = 0
average = 0.0
pos = 0
neg = 0

print("Please type in integer numbers. Type in 0 to finish.") 

while True:

    number = int(input("Number:"))
    
    if number == 0:
        break

    if number < 0:
        neg+=1
    else:
        pos+=1    

    count+=1
    sum+=number

print(f"Numbers typed in {count}")
print(f"The sum of the numbers is {sum}")
print(f"The mean of the numbers is {sum/count}")
print(f"Positive numbers {pos}")
print(f"Negative numbers {neg}")





