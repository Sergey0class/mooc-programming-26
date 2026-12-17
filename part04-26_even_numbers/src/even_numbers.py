# Write your solution here


def even_numbers(list: list):
    my_list = []
    size = len(list)

    for i in range(0, size):
        if list[i] % 2 == 0:
            my_list.append(list[i])
    return my_list
