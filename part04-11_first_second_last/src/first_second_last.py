# Write your solution here
# You can test your function by calling it within the following block

def first_word(text):

    first_zero = text.find(" ")
    return text[:first_zero]

def second_word(text):

    one_zero_start = len(first_word(text))+1
    index_zero = text[one_zero_start:].find(" ")

    if index_zero == -1:
        return text[one_zero_start:]
    else:
        
        two_zero_end = index_zero + one_zero_start
        return text[one_zero_start:two_zero_end]
    
def last_word(text):
        
    index_start = -1

    while True:

        if text[index_start] == " ":
            index_start+=1
            return text[index_start:] 
        else:    
            index_start -=1


if __name__ == "__main__":
    sentence = "once upon a time there was a programmer"
    print(first_word(sentence))
    print(second_word("first second"))
    print(last_word(sentence))
