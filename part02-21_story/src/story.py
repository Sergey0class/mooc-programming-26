# Write your solution here

sum_word = ""
copy_word = ""

while True:

    word = input("Please type in a word:")
    
    if word == copy_word or word == "end":
        break
    else:
        copy_word = word
        sum_word += word + " "

print(sum_word) 

