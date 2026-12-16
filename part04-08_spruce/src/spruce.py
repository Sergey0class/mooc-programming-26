# Write your solution here
# You can test your function by calling it within the following block

def spruce(size):

    index1 = size - 1
    index_last = index1
    index2 = 1

    result = "a spruce!"+"\n"

    while size >= 1:

        result+= index1*" " + index2*"*" + "\n"

        index1 -=1
        index2 +=2 
        size -=1

    result += (index_last)*" " + "*"

    print(result)
       
if __name__ == "__main__":
    spruce(20)