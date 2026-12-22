# Write your solution here

def anagrams(text1: str, text2: str):
    print(sorted(text1), sorted(text2))
    return sorted(text1) == sorted(text2)

