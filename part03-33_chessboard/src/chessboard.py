# Write your solution here

def chessboard (cell):

    one = "1"
    zero = "0"
    result = ""

    count1 = 1
    count2 = 1

    if cell % 2 != 0:

        while count1 <= cell:

            count3 = cell

            while count3 > 0:

                if count2 % 2 != 0:
                    result+=one
                else:
                    result+=zero

                count3-=1
                count2+=1

            result+="\n"
            count1+=1

        print(result)

    else:

        while count1 <= cell:

            count3 = cell

            while count3 > 0:

                if count2 % 2 != 0:
                    result+=one
                else:
                    result+=zero

                
                if count3 != 1:
                    count2+=1
                count3-=1

            result+="\n"
            count1+=1

        print(result)



# Testing the function
if __name__ == "__main__":
    chessboard(4)