# Write your solution here

my_list = []

size_index = int(input("How many items:" ))

count = 0;

while size_index > 0:

    item = int(input(f"Item {count +1}:" ))

    my_list.append(item)

    size_index-=1

print(my_list)