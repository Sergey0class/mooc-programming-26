# Write your solution here
# You can test your function by calling it within the following block
def hash_square(number):
    mul = number
    while number > 0:
        print("#"*mul)
        number-=1
if __name__ == "__main__":
    hash_square(5)