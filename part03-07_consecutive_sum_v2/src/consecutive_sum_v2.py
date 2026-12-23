
limit = int(input("Limit:"))

sum =  1
count = 2
print_sum = "The consecutive sum: 1"

while sum < limit:

    print_sum += f" + {count}"
    sum += count
    count += 1
 
print(f"{print_sum} = {sum}")