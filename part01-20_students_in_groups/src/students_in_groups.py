# Write your solution here

import math

countStudent = int(input("How many students on the course?"))
sizeGroup = int(input("Desired group size?"))

print(f"Number of groups formed: {math.ceil(countStudent/sizeGroup)}")