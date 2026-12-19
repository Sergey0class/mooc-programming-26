# Write your solution here


def no_shouting(list_str: list) -> list:

    my_list = []

    for i in list_str:
        if not i.isupper():
            my_list.append(i)

    return my_list
