# Write your solution here


def everything_reversed(list_str: list) -> list:
    my_list = list_str[::-1]

    for i in range(0, len(my_list)):
        my_list[i] = my_list[i][::-1]

    return my_list
