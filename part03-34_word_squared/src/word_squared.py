# Write your solution here

def squared (text, number):

    count1 = 0        
    index = 0
    result =""
    
    while count1 < number:

        count2 = 0

        while count2 < number:

            if  index == len(text):
                index = 0

            result+=text[index]

            count2+=1
            index+=1

        result+="\n"
        count1+=1

    print(result)

# Testing the function
if __name__ == "__main__":
    squared("aybabtu", 5)