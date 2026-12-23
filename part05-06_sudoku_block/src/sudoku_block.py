# Write your solution here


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
