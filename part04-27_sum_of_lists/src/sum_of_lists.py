# Write your solution here


def list_sum(list1: list, list2: list):

    return_list = []

    size = len(list1)

    if len(list2) < len(list1):
        size = len(list2)

    for i in range(size):
        return_list.append(list1[i] + list2[i])

    return return_list
