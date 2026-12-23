import math

width = 30
string = input("Word:")
width_string = math.ceil(len(string)/2)

framed1 = " " * (14 - width_string)

if len(string) % 2 == 0:
    framed2 = (14 - width_string) * " " 
else:
    framed2 = (15 - width_string) * " "

print(f"*"*width)

print("*" + framed1 + string + framed2  + "*")

print(f"*"*width)

 

