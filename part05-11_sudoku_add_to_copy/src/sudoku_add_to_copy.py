def copy_and_add(sudoku: list, row_no: int, column_no: int, number: int)-> list:
    my_list = []
    for i in sudoku:
        my_list.append(i[:])
    my_list[row_no][column_no] = number

    return my_list

def print_sudoku(sudoku: list):

    count1 = 1
    count2 = 1
    
    for i in sudoku:
        for x in i:

            if x != 0:
                print(x,end="")
            else:
                print("_",end="")

            if count1 % 3 == 0:
                print("  ",end="")
            else:
                print(" ",end="")

            count1+=1

        if count2 % 3 == 0:
            print()
            print()
        else:
            print()

        count2+=1     


