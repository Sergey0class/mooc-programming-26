# Write your solution here


def formatted(list_float: list) -> list:
    my_list = []

    for i in list_float:
        x = f"{i:.2f}"
        my_list.append(x)

    return my_list
