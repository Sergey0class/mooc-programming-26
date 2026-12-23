# Write your solution here

word = input("Please type in a word:")
character = input("Please type in a character:")

if character in word:
 
    character_index_start = word.find(character)
    character_index_end = character_index_start + 3
    len_word_max = len(word)

    while True:

        if character_index_end > len(word) or character_index_start == -1:
            break

        print(word[character_index_start:character_index_end])   
                    
        
        word = word[character_index_start +1:] 
        character_index_start = word.find(character)
        character_index_end = character_index_start + 3
        



 
