# Write your solution here


def distinct_numbers(list: list):
    return_list = []
    size = len(list)
    for i in range(size):
        if list[i] in return_list:
            continue
        return_list.append(list[i])
    return sorted(return_list)
