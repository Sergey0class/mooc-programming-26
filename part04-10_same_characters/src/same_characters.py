# Write your solution here
# You can test your function by calling it within the following block

def same_chars(text, number_one, number_two):

    lens = len(text)

    if number_one >= lens or number_two >= lens:
        return False
    
    if text[number_one] != text[number_two]:
        return False

    return True

if __name__ == "__main__":
    print(same_chars("coder", 1, 2))