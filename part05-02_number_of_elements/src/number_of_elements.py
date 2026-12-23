# Write your solution here


def count_matching_elements(my_matrix: list, element: int) -> int:

    result = 0

    for i in my_matrix:
        result += i.count(element)

    return result
