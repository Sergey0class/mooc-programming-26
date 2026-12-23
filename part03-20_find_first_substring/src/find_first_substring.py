# Write your solution here

word = input("Please type in a word:")
character = input("Please type in a character:")

character_check = character in word

if character_check:
 
    character_index_start = word.find(character)
    character_index_end = character_index_start + 3
    len_sub_word = len(word[character_index_start:])

    if len_sub_word >= 3:

        len_word_substr = len(word[character_index_start:character_index_end])

        print(word[character_index_start:character_index_end])


 
