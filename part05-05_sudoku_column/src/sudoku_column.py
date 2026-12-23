# Write your solution here


def column_correct(sudoku: list, column_no: int) -> bool:

    my_list = []

    for i in sudoku:
        my_list.append(i[column_no])

    sum_sudoku_list = sum(my_list)
    sum_sudoku_set = sum(set(my_list))

    if sum_sudoku_list - sum_sudoku_set == 0:
        return True

    return False
