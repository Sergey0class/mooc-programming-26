# Write your solution here


def row_correct(sudoku: list, row_no: int) -> bool:

    sum_sudoku_list = sum(sudoku[row_no])
    sum_sudoku_set = sum(set(sudoku[row_no]))

    if sum_sudoku_list - sum_sudoku_set == 0:
        return True

    return False
