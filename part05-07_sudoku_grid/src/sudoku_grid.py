# Write your solution here


def row_correct(sudoku: list, row_no: int) -> bool:

    sum_sudoku_list = sum(sudoku[row_no])
    sum_sudoku_set = sum(set(sudoku[row_no]))

    if sum_sudoku_list - sum_sudoku_set == 0:
        return True

    return False


def column_correct(sudoku: list, column_no: int) -> bool:

    my_list = []

    for i in sudoku:
        my_list.append(i[column_no])

    sum_sudoku_list = sum(my_list)
    sum_sudoku_set = sum(set(my_list))

    if sum_sudoku_list - sum_sudoku_set == 0:
        return True

    return False


def block_correct(sudoku: list, row_no: int, column_no: int) -> bool:

    my_list = []
    start = row_no
    end = start + 3

    for i in range(start, end):
        my_list.append(sudoku[i][column_no])
        my_list.append(sudoku[i][column_no + 1])
        my_list.append(sudoku[i][column_no + 2])

    sum_sudoku_list = sum(my_list)
    sum_sudoku_set = sum(set(my_list))

    if sum_sudoku_list - sum_sudoku_set == 0:
        return True

    return False


def sudoku_grid_correct(sudoku: list) -> bool:

    result1 = True
    result2 = True
    result3 = True

    for i in range(0, 9):
        result1 = row_correct(sudoku, i)
        result2 = column_correct(sudoku, i)

        if result1 == False or result2 == False:
            break

    for i in range(0, 7, 3):
        if result3 == False:
            break
        for x in range(0, 7, 3):
            if result3 == False:
                break
            result3 = block_correct(sudoku, i, x)

    return result1 and result2 and result3
