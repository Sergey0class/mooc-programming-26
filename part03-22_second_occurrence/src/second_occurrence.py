# Write your solution here

word = input("Please type in a string:")
character = input("Please type in a substring:")

index = 0
len_char = len(character)
index_one = 0
index_two = 1
count = 0

while character in word[index:] and count !=2:

    if count == 0:
        index_one = word[index_one:].find(character)
        index = index_one + len_char
    else:
        index_two = word[index:].find(character) 

    count = count + 1


if count == 2:
    print(f"The second occurrence of the substring is at index {index_one + len_char + index_two}.")
else:
    print("The substring does not occur twice in the string.")   

 

        
        



 
